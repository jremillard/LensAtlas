# Optical disc lens or collimator, 3 elements, 5.4 mm, f/2.88

- lens: US7420609B2/example-5
- source: US7420609B2
- example: Example 5, in text.md
- type: optical disc lens or collimator
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.4
- f_number: 2.88
- half_field_deg: 3
- wavelength_um: 0.5876
- reading: program

## Description

An optical disc lens or collimator by Konica Minolta Opto, Inc. from the patent "Image pick-up lens,
image pick-up unit, and mobile terminal provided with this image pick-up unit". It has 3 elements
and 6 aspheric surfaces. The focal length is 5.4 mm at f/2.88, with a half field of 3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.085 | 1.3 | 1.58913 / 61.2 | element 1, asphere |
| 2 | -40.78 | 0.4 | air | asphere |
| 3 | infinity | 1.16 | air | stop in the patent, stop |
| 4 | -1.807 | 1.46 | 1.5318 / 56 | 3 in the patent, element 2, asphere |
| 5 | -1.144 | 0.1 | air | 4 in the patent, asphere |
| 6 | 7.351 | 0.85 | 1.583 / 30 | 5 in the patent, element 3, asphere |
| 7 | 1.858 | 0.8 | air | 6 in the patent, asphere |
| 8 | infinity | 0.3 | 1.51633 / 64.1 | 7 in the patent |
| 9 | infinity | 0.2 | air | 8 in the patent |
| 10 | infinity | 0.3 | 1.51633 / 64.1 | 9 in the patent |
| 11 | infinity | 1.09689 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0.26753 | -4.6361E-03 | -4.9761E-04 | 2.6586E-05 | -1.6109E-04 | 2.0081E-05 |
| 2 | -48.7757 | -8.773E-03 | 3.2454E-04 | -1.2938E-03 | 3.2365E-04 | 0 |
| 4 | 0.67772 | 2.5747E-04 | -3.0729E-03 | -2.491E-03 | 1.0149E-02 | 0 |
| 5 | -3.00181 | -8.5716E-02 | 3.3917E-02 | -1.6257E-02 | 4.2328E-03 | -3.3895E-04 |
| 6 | -0.01 | -3.3966E-03 | -6.3825E-03 | 2.082E-03 | -2.8069E-04 | 9.1149E-06 |
| 7 | -10.0205 | -2.5342E-02 | 3.4206E-03 | -5.1788E-04 | 4.8143E-05 | -2.6877E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.4 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.09 | mm | 0.006 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 1.09689). The
  patent means something else, or the number was misread.
