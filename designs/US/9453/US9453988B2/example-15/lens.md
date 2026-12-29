# Camera lens, 6 elements, 4.54 mm

- lens: US9453988B2/example-15
- source: US9453988B2
- example: Example 15, TABLE-US-00015 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.54
- f_number: 1.6
- half_field_deg: 35.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements and 7 aspheric surfaces. The focal length is 4.54 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.9694 | 0.9 | 1.755 / 52.3 | element 1 |
| 2 | 3.1572 | 2.70954 | air |  |
| 3 | 10.2261 | 3.35 | 1.804 / 46.6 | element 2 |
| 4 | -6.2078 | -0.1 | air |  |
| 5 | infinity | 1.46336 | air | stop |
| 6 | -46.5322 | 0.7 | 1.6336 / 23.6 | element 3, asphere |
| 7 | 3.5526 | 0.6 | air | asphere |
| 8 | 5.2381 | 2.45993 | 1.53114 / 55.4 | element 4, asphere |
| 9 | -6.923 | 0.18 | air | asphere |
| 10 | 6.1309 | 2.35 | 1.53114 / 55.4 | element 5, asphere |
| 11 | -14.9534 | 0.72002 | air | asphere |
| 12 | -7.4084 | 0.7 | 1.6336 / 23.6 | element 6, asphere |
| 13 | infinity | 0.05 | air |  |
| 14 | infinity | 1 | 1.5168 / 64.2 |  |
| 15 | infinity | 2.72831 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | 7.3750729E-03 | -4.4875234E-02 | 8.7711092E-03 | 8.0823039E-03 | -4.0228541E-03 | 5.2434158E-04 | 0 |
| 7 | -1 | -2.3059247E-03 | -3.4442646E-02 | -1.5084118E-03 | 1.4113649E-02 | -5.814228E-03 | 6.3610471E-04 | 7.7273291E-05 |
| 8 | 0 | 0 | -4.3404856E-04 | 0 | 0 | 0 | 0 | 0 |
| 9 | 0 | 0 | 2.3409448E-03 | 0 | 0 | 0 | 0 | 0 |
| 10 | -1 | 2.805183E-03 | -8.1637011E-03 | 7.6343195E-03 | -4.0411693E-03 | 9.9029413E-04 | -7.8841258E-05 | 0 |
| 11 | 0 | 4.2705018E-03 | -1.0783004E-02 | 6.8119171E-03 | -3.0809802E-03 | 7.3972472E-04 | -3.2625399E-05 | 0 |
| 12 | -1 | -1.4673569E-02 | 1.7277556E-02 | -1.499768E-02 | 4.5033208E-03 | -2.0173478E-04 | -8.000466E-05 | 0 |

| surface | A10 |
|---|---|
| 6 | 0 |
| 7 | -1.4400348E-05 |
| 8 | 0 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |
| 12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.54 | mm | 0.0182 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
