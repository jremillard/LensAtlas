# Optical disc lens or collimator, 3 elements, 3.83 mm, f/3.6

- lens: US7218461B2/example-7
- source: US7218461B2
- example: Example 7, in text.md
- type: optical disc lens or collimator
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.83
- f_number: 3.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An optical disc lens or collimator by Konica Minolta Opto, Inc. from the patent "Image pickup lens,
image pickup apparatus and mobile terminal". It has 3 elements and one aspheric surface. The focal
length is 3.83 mm at f/3.6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.055 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.131 | 0.84 | 1.5318 / 56 | element 1, asphere |
| 2 | 2.487 | 0.11 | air |  |
| 3 | infinity | 0.47 | air | stop in the patent |
| 4 | -1.091 | 0.86 | 1.5318 / 56 | 3 in the patent, element 2 |
| 5 | -0.862 | 0.43 | air | 4 in the patent |
| 6 | -2.089 | 0.7 | 1.583 / 30 | 5 in the patent, element 3 |
| 7 | 42.471 | 0.4 | air | 6 in the patent |
| 8 | infinity | 0.09 | 1.7415 / 14.7 | 7 in the patent |
| 9 | infinity | 0.557021 | air | 8 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1.094243 | 1.9381E-02 | 1.7716E-02 | 1.4934E-02 | 9.6496E-02 | -1.8217E-01 | 1.4795E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.83 | mm | 0.0153 | printed | lens table of Example 7 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.55 | mm | 0.006 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 0.557021). The
  patent means something else, or the number was misread.
