# Wide-angle lens, 5 elements, 1 mm, f/7.1

- lens: US8767307B2/table-6
- source: US8767307B2
- example: Table 6, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 7.1
- half_field_deg: 81
- wavelength_um: 0.5461
- reading: program

## Description

A wide-angle lens by Olympus Medical Systems Corp. from the patent "Objective optical system". It
has 5 elements and 3 aspheric surfaces. The focal length is 1 mm at f/7.1, with a half field of 81
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 10.7407 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 81.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2864 | 1.51825 / 64.14 |  |
| 2 | infinity | 0 | air |  |
| 3 | infinity | 0.0251 | air | stop |
| 4 | -0.5647 | 0.4382 | 1.53336 / 56 | element 1 |
| 5 | -0.5087 | 0.0215 | air | asphere |
| 6 | -8.536 | 0.5384 | 1.53336 / 56 | element 2 |
| 7 | -2.6765 | 0.0215 | air | asphere |
| 8 | 1.9649 | 0.1432 | 1.93429 / 18.9 | element 3 |
| 9 | 1.2552 | 0.9619 | 1.73234 / 54.68 | element 4 |
| 10 | -3.7653 | 0.0215 | air |  |
| 11 | 3.0262 | 0.1432 | 1.53336 / 56 | element 5, asphere |
| 12 | 2.0404 | 0.2688 | air |  |
| 13 | infinity | 0.2864 | 1.51825 / 64.14 |  |
| 14 | infinity | 0.0716 | air |  |
| 15 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -0.573 | 3.4135E-01 | -1.6667E-01 | 0 |
| 7 | 0.3236 | -5.6866E-01 | 2.9915E-01 | -2.9358E-01 |
| 11 | -0.7326 | -1.2124E-01 | -5.2156E-02 | 4.9143E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 81.0 deg | 0.942 | mm | 0.0188 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- An AI added the object distance and the image distance from the table by hand.
- A second AI compared the numbers with the text of the patent and corrected: half field.
