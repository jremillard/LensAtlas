# Camera lens, 15 elements, 160.019 mm, f/2.87

- lens: US8238044B2/example-5
- source: US8238044B2
- example: Example 5, in text.md
- type: camera lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 160.019
- f_number: 2.87
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program
- magnification: 0 to -1

## Description

A camera lens by Nikon Corporation from the patent "Imaging lens, imaging apparatus, and method for
manufacturing imaging lens". It has 15 elements with spherical surfaces only. The focal length is
160.019 mm at f/2.87. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object: see the table.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | object distance | magnification | d11 | d16 | d17 | d22 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 160.019 | 2.87 | infinity | 0 | 1.43518 | 26.05596 | 29.17815 | 2.24602 | 37.29034 |
| 2 | not given | not given | 309.7139 | -0.5 | 13.21354 | 14.2776 | 15.21786 | 16.20631 | 37.42219 |
| 3 | not given | not given | 196.9169 | -1 | 25.04256 | 2.44858 | 5.25829 | 26.16588 | 37.29068 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 189.3966 | 11.5 | 1.603 / 65.47 | element 1 |
| 2 | -256.557 | 0.2182 | air |  |
| 3 | 66.3234 | 14 | 1.456 / 91.38 | element 2 |
| 4 | 488.9346 | 2.5 | air |  |
| 5 | -800 | 3.5 | 1.85026 / 32.35 | element 3 |
| 6 | 181.6514 | 7 | air |  |
| 7 | 76.7085 | 7 | 1.49782 / 82.56 | element 4 |
| 8 | 477.4907 | 0.1 | air |  |
| 9 | 44.6509 | 2.8004 | 1.788 / 47.38 | element 5 |
| 10 | 27.8882 | 11.5 | 1.456 / 91.2 | element 6 |
| 11 | 140.9438 | d11 | air |  |
| 12 | 177.9173 | 2.2404 | 1.67 / 57.34 | element 7 |
| 13 | 37.647 | 4.5 | air |  |
| 14 | -235.9017 | 2.1603 | 1.696797 / 55.52 | element 8 |
| 15 | 29.158 | 4.4442 | 1.84666 / 23.78 | element 9 |
| 16 | 58.5189 | d16 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | 84.6544 | 4.5 | 1.49782 / 82.52 | element 10 |
| 19 | -66.7276 | 0.2182 | air |  |
| 20 | 56.2011 | 8 | 1.49782 / 82.52 | element 11 |
| 21 | -43.4875 | 1.4402 | 1.7495 / 35.04 | element 12 |
| 22 | -113.1902 | d22 | air |  |
| 23 | -88.9707 | 2 | 1.6727 / 32.11 | element 13 |
| 24 | 38.1868 | 5 | air |  |
| 25 | 53.0515 | 10 | 1.801 / 34.96 | element 14 |
| 26 | -43.0712 | 0.5 | air |  |
| 27 | -45.8497 | 1.6003 | 1.603 / 65.47 | element 15 |
| 28 | 76.3227 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 160.019 | mm | 0.64 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
