# Wide-angle lens, 7 elements, 3.694 mm, f/1.6

- lens: US10502933B2/embodiment-5
- source: US10502933B2
- example: Embodiment 5, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.694
- f_number: 1.6
- half_field_deg: 100
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 7 elements and 14 aspheric surfaces. The focal length is 3.694 mm at
f/1.6, with a half field of 100 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 100 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.04752593 | 0.8 | 2.001 / 29.13 | element 1, asphere |
| 2 | 9.36942059 | 11.132 | air | asphere |
| 3 | -24.07538326 | 0.8 | 1.702 / 41.15 | element 2, asphere |
| 4 | 14.17078456 | 2.918 | air | asphere |
| 5 | 48067.86686 | 10.874 | 2.002 / 19.32 | element 3 |
| 6 | -20.05419554 | 11.836 | air | asphere |
| 7 | infinity | 0.2 | air | stop, asphere |
| 8 | 128.1427365 | 2.357 | 1.497 / 81.56 | element 4, asphere |
| 9 | -13.7186201 | 0.2 | air | asphere |
| 10 | 10.05654735 | 3.919 | 1.497 / 81.56 | element 5, asphere |
| 11 | -12.61469465 | 0.2 | air | asphere |
| 12 | -14.92455429 | 6.785 | 2.002 / 19.32 | element 6, asphere |
| 13 | 65.44491518 | 2.195 | air | asphere |
| 14 | 9.151216693 | 4.509 | 1.487 / 70.44 | element 7, asphere |
| 15 | 15.68184913 | 1.274 | air | asphere |
| 16 | infinity | 1 | 1.517 / 64.2 |  |
| 17 | infinity | 1.009 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.4977522 | -7.818697E-06 | 0 | 0 | 0 |
| 2 | 0.005230785 | 1.355186E-05 | 0 | 0 | 0 |
| 3 | 0 | -1.10028E-05 | 1.251689E-07 | 3.903884E-09 | -1.957948E-11 |
| 4 | 0 | 1.945605E-05 | -6.684149E-07 | 4.244273E-09 | 2.623831E-10 |
| 6 | 0 | -1.993607E-05 | -8.120822E-07 | 0 | 0 |
| 7 | 0 | 6.352256E-06 | -2.483224E-07 | 0 | 0 |
| 8 | 0 | 5.514564E-05 | -1.081438E-05 | 0 | 0 |
| 9 | 0 | -1.053793E-04 | -2.54285E-06 | 0 | 0 |
| 10 | 0 | -3.465284E-04 | -4.48923E-07 | 0 | 0 |
| 11 | 0 | -1.271129E-04 | 1.605971E-06 | 0 | 0 |
| 12 | 0 | 1.966834E-04 | 8.811723E-07 | 0 | 0 |
| 13 | 0 | 1.246335E-04 | -2.133064E-08 | 0 | 0 |
| 14 | 0 | -2.473171E-04 | -1.847262E-06 | -1.795922E-08 | -1.782672E-09 |
| 15 | 0 | 8.439771E-05 | 5.573526E-07 | -4.78974E-08 | -2.77346E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.6938 | mm | 0.0148 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -14.887 | mm | 0.119 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -12.551 | mm | 0.1 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 19.831 | mm | 0.159 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 25.011 | mm | 0.2 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 11.916 | mm | 0.0953 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -11.532 | mm | 0.0923 | printed | TABLE-US-00015 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 36.652 | mm | 0.293 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful values** `f_element3` (calculated 20.0081), `f_element6` (calculated -11.6371): printed
  element focal length is 1-2% off for the high-index, high-dispersion glass; apparently computed at
  another wavelength than the listed index.
- The focus on the axis is not sharp with the printed numbers and F-number. A number may be
  misprinted in the patent.
