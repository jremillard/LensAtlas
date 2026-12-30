# Wide-angle lens, 7 elements, 1.278 mm, f/1.84

- lens: US12748284B2/embodiment-5
- source: US12748284B2
- example: Embodiment 5, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.278
- f_number: 1.84
- half_field_deg: 95
- wavelength_um: 0.5461
- reading: program

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It
has 7 elements and 12 aspheric surfaces. The focal length is 1.278 mm at f/1.84, with a half field
of 95 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is that of the d
  line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 95 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.0939 | 2.0982 | 1.776 / 49.6 | element 1 |
| 2 | 4.1147 | 2.3215 | air |  |
| 3 | -20.5853 | 0.7947 | 1.539 / 56.5 | element 2, asphere |
| 4 | 2.0847 | 2.0949 | air | asphere |
| 5 | -46.0429 | 3.36 | 1.657 / 21.5 | element 3, asphere |
| 6 | -4.4261 | 0.5536 | air | asphere |
| 7 | infinity | 0.3436 | air | stop |
| 8 | 4.6393 | 1.3275 | 1.52 / 74.7 | element 4, asphere |
| 9 | -2.7953 | 0.1724 | air | asphere |
| 10 | 11.8275 | 0.28 | 1.674 / 20.4 | element 5, asphere |
| 11 | 2.165 | 0.2068 | air | asphere |
| 12 | 4.1713 | 2.6477 | 1.539 / 56.5 | element 6, asphere |
| 13 | -2.4277 | 0.1 | air | asphere |
| 14 | -2.4215 | 0.87 | 1.657 / 21.5 | element 7, asphere |
| 15 | -3.0219 | 0.4646 | air | asphere |
| 16 | infinity | 0.4 | 1.519 / 64.2 |  |
| 17 | infinity | 0.4646 | air |  |
| 18 | infinity | 0.4 | 1.519 / 64.2 |  |
| 19 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.849135E-02 | -1.61798E-03 | 6.516997E-05 | -1.014295E-06 |
| 4 | 0 | 1.86472E-02 | 4.142165E-03 | 1.653208E-03 | -4.331883E-04 |
| 5 | 0 | -5.446925E-03 | 1.129655E-03 | -5.726133E-04 | 6.859103E-05 |
| 6 | 0 | 1.74716E-03 | -6.120519E-04 | 3.490581E-04 | -3.09558E-05 |
| 8 | 0 | -1.376905E-03 | -1.339332E-03 | -2.009276E-04 | -8.022427E-04 |
| 9 | 0 | -7.616649E-03 | 7.427435E-04 | -9.123688E-04 | -2.565169E-04 |
| 10 | 0 | -8.208224E-02 | 1.160298E-02 | -1.475888E-03 | 5.782955E-04 |
| 11 | 0 | -6.46106E-02 | 7.864177E-03 | -1.798978E-04 | -1.646844E-04 |
| 12 | 0 | 5.559983E-03 | -4.437868E-03 | 1.032838E-03 | -9.195085E-05 |
| 13 | 0 | -3.757198E-02 | 2.459955E-02 | -4.524837E-03 | 3.275781E-04 |
| 14 | 0 | 1.484307E-03 | 1.312264E-02 | -3.229362E-03 | 1.93787E-04 |
| 15 | 0 | 3.928181E-02 | -6.958779E-03 | 4.762347E-04 | -7.546498E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.278 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -9.0779 | mm | 0.0726 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.4707 | mm | 0.0278 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.2175 | mm | 0.0577 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.575 | mm | 0.0286 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.9771 | mm | 0.0318 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 3.3136 | mm | 0.0265 | printed | TABLE-US-00009 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -43.5873 | mm | 0.349 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 1.8291 | mm | 0.00732 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Image height 2.879 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, aspheric terms.
- Table 10 coefficients A-D are not powers of r in mm. They were read as Q-con (Forbes) coefficients
  of r divided by the effective radius of Table 9 and converted to A4-A10; the patent's formula does
  not say this, but only this reading gives sharp images and about the printed image height.
- The focus on the axis is not sharp with the printed numbers and F-number. A number may be
  misprinted in the patent.
- Index: the patent does not say for which light it is. 3 of the 6 materials are known glasses and
  plastics that have this index at the e line (546.1 nm), none at the d line: 1.519 is the glass
  with 1.51680 at the d line.
