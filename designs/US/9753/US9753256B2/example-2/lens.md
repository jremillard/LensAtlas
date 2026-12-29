# Camera lens, 6 elements, 9.32 mm

- lens: US9753256B2/example-2
- source: US9753256B2
- example: Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.32
- f_number: 2
- half_field_deg: 17.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements with spherical surfaces only. The focal length is 9.32 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.7495 | 1.3 | 1.5891 / 61.1 | element 1 |
| 2 | 6.3224 | 1.70175 | air |  |
| 3 | -259.9001 | 2.30075 | 1.618 / 63.3 | element 2 |
| 4 | -12.5331 | 0.1 | air |  |
| 5 | 5.639 | 2.5 | 1.883 / 40.8 | element 3 |
| 6 | 10.9906 | 0.76316 | air |  |
| 7 | infinity | 0.2951 | air | stop |
| 8 | -41.188 | 0.80359 | 1.9229 / 18.9 | element 4 |
| 9 | 5.8918 | 0.80239 | air |  |
| 10 | -12.1077 | 2.5 | 1.883 / 40.8 | element 5 |
| 11 | -6.6584 | 0.10064 | air |  |
| 12 | 8.0472 | 2.30312 | 1.618 / 63.3 | element 6 |
| 13 | -60 | 5 | air |  |
| 14 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.16109 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.32 | mm | 0.0373 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
