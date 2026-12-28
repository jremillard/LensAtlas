# Wide-angle lens, 4 elements, 2.276 mm, f/2.8

- lens: US9804361B2/embodiment-3
- source: US9804361B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.276
- f_number: 2.8
- half_field_deg: 80
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical image
capturing system". It has 4 elements and 8 aspheric surfaces. The focal length is 2.276 mm at f/2.8,
with a half field of 80 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 80 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.99104629 | 2.5 | 1.544 / 56.09 | element 1, asphere |
| 2 | 1.951140578 | 2.268 | air | asphere |
| 3 | -5.590767151 | 1.884 | 1.549 / 52.08 | element 2, asphere |
| 4 | -2.741238193 | 1.474 | air | asphere |
| 5 | infinity | 0.205 | air | stop |
| 6 | 3.556361508 | 1.539 | 1.544 / 56.09 | element 3, asphere |
| 7 | -1.700019515 | 0.255 | air | asphere |
| 8 | -1.700446048 | 0.3 | 1.642 / 22.46 | element 4, asphere |
| 9 | -6.831193743 | 1.605 | air | asphere |
| 10 | infinity | 0.7 | 1.517 / 64.13 |  |
| 11 | infinity | 1.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 25.23603 | -4.214755E-04 | 1.714665E-05 | -2.551494E-07 | 1.17852E-09 |
| 2 | -0.07091173 | -2.169702E-03 | -9.245681E-04 | 2.12228E-04 | -5.286495E-05 |
| 3 | 0.9510579 | -1.282011E-02 | 1.114294E-03 | -2.535941E-04 | -2.462792E-05 |
| 4 | -1.781409 | -3.999361E-03 | -7.501831E-04 | 1.354923E-05 | 1.198942E-06 |
| 6 | 1.745374 | -3.108307E-03 | -4.343323E-02 | 6.434482E-02 | -6.710438E-02 |
| 7 | 0.1775174 | -4.679386E-03 | -3.787265E-02 | 3.860467E-02 | -1.58584E-02 |
| 8 | 0.3642417 | -3.580625E-02 | -3.038253E-02 | 6.969857E-02 | -2.363778E-02 |
| 9 | -81.41127 | -4.290278E-02 | 2.732868E-02 | 4.342533E-03 | -2.879672E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.2756 | mm | 0.0091 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.84697 | mm | 0.0308 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 7.91221 | mm | 0.0633 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.35012 | mm | 0.0188 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.57807 | mm | 0.0286 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element4` (calculated -3.60901): the printed focal length is computed at the
  555 nm reference wavelength, the table's indices are d-line values (shifting n to 555 nm
  reproduces it).
