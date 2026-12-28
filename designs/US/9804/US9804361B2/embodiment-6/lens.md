# Wide-angle lens, 4 elements, 1.535 mm, f/2.02

- lens: US9804361B2/embodiment-6
- source: US9804361B2
- example: Embodiment 6, TABLE-US-00024 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.535
- f_number: 2.02
- half_field_deg: 81
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical image
capturing system". It has 4 elements and 6 aspheric surfaces. The focal length is 1.535 mm at
f/2.02, with a half field of 81 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 600 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 81 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.30143084 | 0.8 | 1.786 / 44.2 | element 1 |
| 2 | 2.651835012 | 3.726 | air |  |
| 3 | -3.721671685 | 2.491 | 1.632 / 23.42 | element 2, asphere |
| 4 | -2.272 | 0.183 | air | asphere |
| 5 | -4.250074919 | 0.85 | 1.531 / 56.04 | element 3, asphere |
| 6 | -4.058905193 | 1.382 | air | asphere |
| 7 | infinity | 2.096 | air | stop |
| 8 | 4.996275327 | 2.072 | 1.531 / 56.04 | element 4, asphere |
| 9 | -3.302412569 | 0.05 | air | asphere |
| 10 | infinity | 0.85 | 1.517 / 64.13 |  |
| 11 | infinity | 1.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -0.1775775 | 1.416711E-03 | -1.829725E-03 | 3.991219E-04 | -2.294006E-05 | 9.315624E-08 | -1E-14 |
| 4 | -1.030373 | 1.145144E-02 | -1.644609E-03 | 1.87502E-04 | -8.921764E-06 | -2.888215E-08 | -2E-14 |
| 5 | -273147.5 | -1.568319E-02 | 7.408148E-03 | -5.548433E-04 | -5.128645E-06 | -2.4016E-10 | 0 |
| 6 | -213011.1 | -4.237859E-02 | 1.587926E-02 | -2.464646E-03 | 1.380411E-04 | -3.427E-11 | 0 |
| 8 | -4.56231 | 7.262222E-04 | 6.437213E-04 | -2.975514E-04 | 4.738674E-06 | -3.663E-11 | -2E-14 |
| 9 | -11.95501 | -1.993611E-02 | 6.984479E-03 | -1.158393E-03 | 5.907533E-05 | -1.574E-11 | -2E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.5348 | mm | 0.00614 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.254 | mm | 0.034 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.49 | mm | 0.0439 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 66.498 | mm | 0.532 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.086 | mm | 0.0327 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element2` (calculated 5.54158): the printed focal length is computed at the
  555 nm reference wavelength, the table's indices are d-line values (shifting n to 555 nm
  reproduces it).
