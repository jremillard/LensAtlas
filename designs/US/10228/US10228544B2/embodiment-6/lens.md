# Wide-angle lens, 8 elements, 1.799 mm, f/1.2

- lens: US10228544B2/embodiment-6
- source: US10228544B2
- example: Embodiment 6, TABLE-US-00019 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.799
- f_number: 1.2
- half_field_deg: 80
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical image
capturing system". It has 8 elements and 16 aspheric surfaces. The focal length is 1.799 mm at
f/1.2, with a half field of 80 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 80.0019 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -170.7343334 | 7.52 | 1.497 / 81.61 | element 1, asphere |
| 2 | 17.34995131 | 24.324 | air | asphere |
| 3 | -104.8524943 | 4.721 | 1.639 / 44.87 | element 2, asphere |
| 4 | 14.9061928 | 8.049 | air | asphere |
| 5 | -97.02023992 | 39.313 | 2.003 / 19.32 | element 3, asphere |
| 6 | -28.30030412 | 3.445 | air | asphere |
| 7 | 8.679254083 | 3.407 | 1.661 / 20.4 | element 4, asphere |
| 8 | 5.386046204 | 4.344 | air | asphere |
| 9 | infinity | 1.077 | air | stop |
| 10 | 11.110907 | 4.815 | 1.497 / 81.61 | element 5, asphere |
| 11 | -8.52093511 | 2.625 | air | asphere |
| 12 | -8.013128971 | 1.169 | 1.661 / 20.4 | element 6, asphere |
| 13 | 31.37125086 | 0.635 | air | asphere |
| 14 | -29.64872917 | 2.585 | 1.497 / 81.61 | element 7, asphere |
| 15 | -7.033031619 | 0.05 | air | asphere |
| 16 | 12.07947786 | 9.318 | 2.001 / 29.13 | element 8, asphere |
| 17 | -46.69900375 | 1 | air | asphere |
| 18 | infinity | 0.3 | 1.517 / 64.2 |  |
| 19 | infinity | 0.699 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 7.894033 | 5.333454E-06 | -4.758083E-10 | -1.886676E-13 | 8.296853E-17 |
| 2 | -0.3788562 | -2.409881E-05 | -9.02718E-09 | 1.008199E-10 | -4.059811E-14 |
| 3 | -3.184856 | 1.244563E-06 | 1.634623E-09 | 2.950062E-12 | -4.650102E-15 |
| 4 | -0.04861005 | -2.256919E-05 | -3.372145E-08 | -5.846059E-11 | -7.696123E-13 |
| 5 | -1.069175 | 3.809418E-06 | 6.302888E-09 | 3.309783E-11 | 4.639312E-14 |
| 6 | -1.001094 | 1.419848E-05 | 2.403291E-07 | -1.8475E-09 | 3.686305E-12 |
| 7 | 0.009189787 | -2.049173E-04 | -8.242483E-07 | 1.188838E-07 | -9.588679E-10 |
| 8 | -0.002202689 | -5.69496E-04 | -1.082842E-05 | 7.326892E-07 | -9.465156E-09 |
| 10 | -0.3497016 | -6.366809E-05 | 1.149904E-08 | -2.331187E-07 | 3.430276E-09 |
| 11 | 0.05036818 | 2.750097E-04 | -1.082315E-05 | 1.549108E-07 | -4.367885E-11 |
| 12 | 0.1253105 | 2.645454E-05 | -9.837898E-07 | 8.155852E-07 | -1.109404E-08 |
| 13 | -15.712 | -1.862266E-04 | 4.565016E-06 | 6.791231E-07 | -1.597944E-08 |
| 14 | -50 | 2.590479E-04 | 7.567558E-06 | 4.329546E-07 | -1.202629E-08 |
| 15 | -0.8998607 | 2.816869E-04 | 1.077331E-05 | 1.822003E-07 | -1.214532E-09 |
| 16 | -0.1430685 | -4.51653E-05 | 6.08624E-07 | 8.957219E-09 | -4.083764E-11 |
| 17 | -46.22954 | 6.882074E-05 | 3.668719E-07 | 2.128179E-08 | 8.566527E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.799 | mm | 0.0072 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -31.2033 | mm | 0.25 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -20.0233 | mm | 0.16 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 30.6599 | mm | 0.245 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -36.3226 | mm | 0.291 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 10.5412 | mm | 0.0843 | printed | TABLE-US-00019 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -9.45995 | mm | 0.0757 | printed | TABLE-US-00019 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 17.8324 | mm | 0.143 | printed | TABLE-US-00019 or the text next to it |
| f_element8 | focal length of element 8 in air |  | 10.352 | mm | 0.0828 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element3` (calculated 30.965): printed 30.6599 is the value at the 555 nm
  reference wavelength; the table's d-line index gives 30.965.
- **Doubtful value** `f_element6` (calculated -9.54352): printed -9.45995 is the value at the 555 nm
  reference wavelength; the table's d-line index gives -9.544.
