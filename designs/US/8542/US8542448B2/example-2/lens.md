# Miniature camera lens, 5 elements, 7.85 mm, f/2.8

- lens: US8542448B2/example-2
- source: US8542448B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.85
- f_number: 2.8
- half_field_deg: 37.979
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens, imaging apparatus and
portable terminal device". It has 5 elements and 10 aspheric surfaces. The focal length is 7.85 mm
at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.979 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | stop |
| 2 | 4.4802 | 0.8835 | 1.68986 / 53.2 | element 1, asphere |
| 3 | -51.3955 | 0.301 | air | asphere |
| 4 | -11.2764 | 0.65 | 1.63171 / 23.3 | element 2, asphere |
| 5 | 10.0488 | 0.4861 | air | asphere |
| 6 | 5.2185 | 0.712 | 1.68986 / 53.2 | element 3, asphere |
| 7 | 6.7507 | 1.2994 | air | asphere |
| 8 | -13.6435 | 1.2573 | 1.53112 / 55.4 | element 4, asphere |
| 9 | -2.2896 | 0.254 | air | asphere |
| 10 | 19.0661 | 1.0444 | 1.50956 / 56.5 | element 5, asphere |
| 11 | 2.0718 | 1.321 | air | asphere |
| 12 | infinity | 0.3 | 1.51825 / 64.1 |  |
| 13 | infinity | 1.1417 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | 2.274473 | -1.0867445E-04 | -7.0700871E-03 | -4.7702336E-03 | 9.9876891E-03 | -1.0254961E-02 | 2.1777731E-03 | 1.7363575E-03 |
| 3 | 18.792893 | 1.4887894E-03 | -1.3024541E-02 | 7.9055386E-03 | -3.8083515E-03 | 3.463813E-03 | -2.4193687E-03 | -9.2310846E-04 |
| 4 | 16.446809 | 5.197321E-03 | -6.5011235E-03 | 1.5825051E-02 | -3.3658667E-03 | 7.1511388E-03 | -7.2564098E-03 | -3.2206785E-04 |
| 5 | 8.7729286 | 2.0584444E-03 | -2.1526942E-02 | 2.0316471E-02 | 2.7536033E-03 | -1.5315624E-03 | -2.4387401E-03 | 3.0158479E-04 |
| 6 | -13.84473 | -6.4839751E-03 | -1.6502792E-02 | -1.0751912E-04 | 2.7735051E-03 | 2.8254564E-03 | -2.4153767E-03 | 9.5719885E-04 |
| 7 | -27.175779 | -4.0561762E-03 | -1.0789741E-02 | -2.4097992E-04 | 1.1293396E-04 | 6.1600782E-04 | -8.3544753E-05 | 1.4808904E-04 |
| 8 | 14.299905 | 1.1685255E-03 | -1.7438475E-03 | 5.8203725E-03 | -2.0761412E-03 | -9.3910685E-04 | 2.9758505E-04 | 5.2252684E-05 |
| 9 | -4.5983808 | -8.4636881E-03 | 1.3787508E-03 | 1.2422599E-03 | 6.5833052E-04 | -6.5627483E-04 | 1.0716329E-04 | -5.4582236E-06 |
| 10 | -15.174418 | -1.3842331E-02 | -1.2824758E-02 | 2.2140203E-03 | -9.7724127E-05 | 1.0097307E-04 | 1.9623729E-05 | -1.0211352E-05 |
| 11 | -5.4788536 | -5.9362225E-03 | -1.7007892E-02 | 5.0884361E-03 | 5.4825985E-04 | -5.8918611E-04 | 1.1156463E-04 | -6.1031809E-06 |

| surface | A10 |
|---|---|
| 2 | -8.8820602E-04 |
| 3 | 5.7618397E-04 |
| 4 | 1.0061244E-03 |
| 5 | 1.8892967E-04 |
| 6 | -1.9923798E-04 |
| 7 | -4.318623E-05 |
| 8 | -2.2892374E-05 |
| 9 | 1.8550019E-06 |
| 10 | 7.2024209E-07 |
| 11 | -1.883594E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.85 | mm | 0.0314 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.01 | mm | 0.0481 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.31 | mm | 0.0665 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 28.01 | mm | 0.224 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.99 | mm | 0.0399 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants,
  aspheric terms.
- Field: the plots of the patent are labelled up to this angle.
