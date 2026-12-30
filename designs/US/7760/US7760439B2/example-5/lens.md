# Zoom lens, 5 elements, 4.3 to 12.2 mm, f/3 to 6

- lens: US7760439B2/example-5
- source: US7760439B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.3 to 12.2
- f_number: 3 to 6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Variable power optical system, imaging
lens device and digital apparatus". It has 5 elements and 6 aspheric surfaces. The patent prints no
focal length; the table gives 4.279 mm. The focal length is 4.3 to 12.2 mm at f/3 to 6. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d7 | d9 |
|---|---|---|---|---|---|---|
| 1 | 4.3 | 3 | not given | 8.314 | 1.4 | 2.525 |
| 2 | 8.5 | 4.7 | not given | 3.2 | 6.705 | 1.596 |
| 3 | 12.2 | 6 | not given | 1.4 | 9.84 | 1 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.056 | 0.8 | 1.53048 / 55.72 | element 1, asphere |
| 2 | 6.929 | 1.91 | 1.5834 / 30.23 | element 2 |
| 3 | 28.038 | d3 | air | asphere |
| 4 | infinity | 0.1 | air | stop |
| 5 | 3.171 | 1.342 | 1.85335 / 39.62 | element 3, asphere |
| 6 | -6.828 | 1.183 | 1.72284 / 25.43 | element 4 |
| 7 | 2.898 | d7 | air | asphere |
| 8 | 45.88 | 1.926 | 1.53048 / 55.72 | element 5, asphere |
| 9 | -4.449 | d9 | air | asphere |
| 10 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.23E-03 | -4.9E-05 | 2.2E-06 | -4.13E-08 |
| 3 | 0 | 2E-04 | -4.12E-05 | 4.99E-06 | -1.92E-07 |
| 5 | 0 | -8.17E-04 | -3.7E-04 | 2.12E-04 | -6.7E-05 |
| 7 | 0 | 1.04E-02 | 9.21E-04 | 5.27E-04 | -1.1E-04 |
| 8 | 0 | 1.06E-03 | -1.34E-04 | 1.23E-05 | -9.04E-08 |
| 9 | 0 | 6.05E-03 | -3.84E-04 | 2.29E-05 | -2.4E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.3 | mm | 0.0258 | printed | last thickness of the lens table in text.md |
| f_2 | focal length | position 2 | 8.5 | mm | 0.0536 | printed | last thickness of the lens table in text.md |
| f_3 | focal length | position 3 | 12.2 | mm | 0.0488 | printed | last thickness of the lens table in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.035 | printed | last thickness of the lens table in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.03 | printed | last thickness of the lens table in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.066 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 4.279 mm follows from the table.
- The positions were added in the second check: the printed focal length follows from the spaces at
  each of them.
