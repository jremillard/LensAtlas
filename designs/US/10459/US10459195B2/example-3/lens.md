# Wide-angle lens, 6 elements, 2.42 mm, f/2.3

- lens: US10459195B2/example-3
- source: US10459195B2
- example: Example 3, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.42
- f_number: 2.3
- half_field_deg: 56
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by NANCHANG O-FILM OPTICAL-ELECTRONIC TECH CO., LTD. from the patent "Imaging lens
and imaging apparatus". It has 6 elements and 4 aspheric surfaces. The focal length is 2.42 mm at
f/2.3, with a half field of 56 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 56.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.6664 | 1.5 | 1.64 / 60.08 | element 1 |
| 2 | 4.2222 | 1.4904 | air |  |
| 3 | -58.8051 | 1.5 | 1.53112 / 55.3 | element 2, asphere |
| 4 | 2.8236 | 1.4958 | air | asphere |
| 5 | 11.2727 | 6.5218 | 1.8919 / 37.13 | element 3 |
| 6 | -10.5747 | 0.3459 | air |  |
| 7 | infinity | 0.9573 | air | stop |
| 8 | 5.3412 | 2.3529 | 1.497 / 81.61 | element 4 |
| 9 | -4.0035 | 0.1024 | air |  |
| 10 | -275.4543 | 1.5 | 1.53112 / 55.3 | element 5, asphere |
| 11 | -3.8455 | 0.1 | air | asphere |
| 12 | -3.2208 | 1.506 | 1.95906 / 17.47 | element 6 |
| 13 | -7.2245 | 3.0001 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -21121.444 | -1.0421876E-18 | 8.7389063E-03 | 4.9040275E-03 | -1.3676446E-03 | -1.8580088E-03 | 4.4834484E-04 | 3.0431276E-04 |
| 4 | 0.0120456 | -1.2223112E-17 | 3.309714E-02 | -3.4880653E-02 | 3.7323115E-02 | -4.9715039E-03 | -2.1837771E-02 | 9.1552861E-03 |
| 10 | -0.36796498 | -3.4186835E-17 | -3.6762644E-03 | -5.5745274E-03 | 3.1345948E-03 | -1.3677035E-04 | -4.7280595E-04 | 2.5480785E-05 |
| 11 | -0.0395467 | 0 | -2.6956034E-03 | 3.8016175E-03 | -4.5950501E-03 | 1.1232858E-03 | 9.2795821E-04 | -4.9657092E-04 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -7.3564223E-05 | -3.2113537E-05 | 7.3337699E-06 | 2.2258255E-06 | -4.6484626E-07 | -9.6650458E-08 | 1.813389E-08 |
| 4 | 6.15528E-03 | -3.5928311E-03 | -9.4385007E-04 | 6.9075031E-04 | 8.1843202E-05 | -7.2081534E-05 | -4.2473239E-06 |
| 10 | 3.7109931E-05 | -1.6076051E-06 | -1.7104351E-06 | 5.4859112E-08 | 4.7856787E-08 | -1.0641667E-09 | -7.9928029E-10 |
| 11 | -7.9074282E-05 | 7.0519739E-05 | 1.9643751E-06 | -5.2373882E-06 | 1.5219977E-07 | 2.176709E-07 | -1.2950218E-08 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | 2.3724518E-09 | -3.9518255E-10 | -2.4984199E-11 | 3.6610448E-12 |
| 4 | 3.9219067E-06 | 1.4645908E-07 | -8.7325459E-08 | -3.051337E-09 |
| 10 | 1.1018144E-11 | 7.3282236E-12 | -4.7231865E-14 | -2.838119E-14 |
| 11 | -4.7937011E-09 | 3.6980213E-10 | 4.3624044E-11 | -3.8220799E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.42 | mm | 0.00968 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
