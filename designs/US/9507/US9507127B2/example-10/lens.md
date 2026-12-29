# Camera lens, 7 elements, 5.07 mm

- lens: US9507127B2/example-10
- source: US9507127B2
- example: Example 10, TABLE-US-00010 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.07
- f_number: 1.6
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 7
elements with spherical surfaces only. The focal length is 5.07 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20.8811 | 0.7999 | 1.5891 / 61.1 | element 1 |
| 2 | 5.0328 | 1.4999 | air |  |
| 3 | 76.2125 | 2.1998 | 1.9229 / 18.9 | element 2 |
| 4 | -15.7371 | 0.2496 | air |  |
| 5 | 5.5323 | 2.1999 | 1.618 / 63.3 | element 3 |
| 6 | -13.2582 | 0.2 | air |  |
| 7 | infinity | 0.7001 | air | stop |
| 8 | -6.6598 | 0.7999 | 1.9229 / 18.9 | element 4 |
| 9 | 8.7959 | 0.5 | air |  |
| 10 | infinity | 2.5995 | 1.9037 / 31.3 | element 5 |
| 11 | -5.992 | 0.1072 | air |  |
| 12 | 6.3803 | 3.0002 | 1.618 / 63.3 | element 6 |
| 13 | -20.8543 | 0.8502 | air |  |
| 14 | -11.9979 | 0.8502 | 1.7847 / 26.3 | element 7 |
| 15 | infinity | 0.7 | air |  |
| 16 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 17 | infinity | 1.96081 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.07 | mm | 0.0203 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
