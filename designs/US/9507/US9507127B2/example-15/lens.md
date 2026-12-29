# Camera lens, 7 elements, 4.7 mm

- lens: US9507127B2/example-15
- source: US9507127B2
- example: Example 15, TABLE-US-00015 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.7
- f_number: 1.5
- half_field_deg: 34.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 7
elements and 7 aspheric surfaces. The focal length is 4.7 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.2458 | 1.196 | 1.5891 / 61.1 | element 1 |
| 2 | 3.6265 | 2.5171 | air |  |
| 3 | -14.5774 | 3.5001 | 1.9037 / 31.3 | element 2 |
| 4 | -7.5244 | 0.291 | air |  |
| 5 | 12.7833 | 2.7 | 1.5316 / 55.5 | element 3, asphere |
| 6 | -9.6384 | 0.2 | air | asphere |
| 7 | infinity | 0.7499 | air | stop |
| 8 | -6.971 | 0.8 | 1.6335 / 23.6 | element 4, asphere |
| 9 | 8.4963 | 0.6 | air | asphere |
| 10 | 20.5762 | 3 | 1.5316 / 55.5 | element 5, asphere |
| 11 | -8.4978 | 0.1072 | air | asphere |
| 12 | 6.6165 | 3.85 | 1.5891 / 61.1 | element 6 |
| 13 | -9.8612 | 0.9829 | air |  |
| 14 | -11.8091 | 0.8502 | 1.6335 / 23.6 | element 7, asphere |
| 15 | infinity | 0.7 | air |  |
| 16 | infinity | 1 | 1.5168 / 64.2 |  |
| 17 | infinity | 2.29905 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 5 | -0.27047827 | -7.4813348E-04 | -1.8441405E-05 | 2.0277048E-06 | -8.5396369E-09 | 2.3880255E-09 | 1.6319156E-09 | 7.8269198E-10 |
| 6 | 3.9312325 | 2.6939532E-03 | -3.4683428E-04 | 1.6177263E-05 | 5.3960643E-07 | 1.0287882E-07 | 9.7803019E-09 | -1.7574842E-09 |
| 8 | -17.929009 | 2.827831E-03 | -3.7452085E-04 | 1.1131976E-05 | 1.444004E-06 | 9.3498955E-08 | -2.3125675E-08 | -8.9450205E-10 |
| 9 | -1 | 7.4775026E-04 | 5.2796034E-04 | -7.503544E-06 | 2.1662263E-07 | -2.8519482E-08 | -7.7133392E-09 | 5.6755554E-10 |
| 10 | 0 | -5.6135718E-03 | 9.8694499E-04 | -3.4444714E-05 | 8.172606E-07 | -2.7151055E-08 | 5.4528596E-10 | -1.7980896E-11 |
| 11 | -2.2813847 | -1.2993216E-03 | -2.3926381E-05 | 1.2266901E-06 | -1.5497796E-07 | -3.2993532E-09 | -1.0009943E-09 | -5.0123124E-11 |
| 14 | 10.504193 | -1.9206224E-03 | -4.9332286E-05 | 4.4667401E-06 | -4.260297E-07 | 4.0393414E-08 | 1.5241597E-08 | -2.2766319E-09 |

| surface | A10 | A11 |
|---|---|---|
| 5 | -4.5375066E-11 | -1.4529089E-12 |
| 6 | -7.4886527E-11 | 1.1617299E-11 |
| 8 | 5.0833882E-10 | -4.1311169E-11 |
| 9 | 4.560006E-11 | -1.4639276E-11 |
| 10 | 9.0843384E-11 | -2.4286307E-12 |
| 11 | -2.2792376E-12 | 1.3811504E-12 |
| 14 | 4.3260163E-11 | 4.681529E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.7 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
