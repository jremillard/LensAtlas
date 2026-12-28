# Wide-angle lens, 6 elements, 3.855 mm, f/2

- lens: US9389397B2/embodiment-5
- source: US9389397B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 3.855
- f_number: 2
- half_field_deg: 45
- wavelength_um: 0.555
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical image
capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.855 mm at f/2,
with a half field of 45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.555 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.21243 | air | stop |
| 2 | 2.35405 | 0.358984 | 1.565 / 58 | element 1, asphere |
| 3 | 9.38053 | 0.347616 | air | asphere |
| 4 | -3.01987 | 0.275724 | 1.514 / 56.8 | element 2, asphere |
| 5 | -3.30736 | 0.076238 | air | asphere |
| 6 | 4.29953 | 0.287822 | 1.65 / 21.4 | element 3, asphere |
| 7 | 3.55801 | 0.51693 | air | asphere |
| 8 | 127.0298 | 0.583653 | 1.514 / 56.8 | element 4, asphere |
| 9 | 3.65301 | 0.152718 | air | asphere |
| 10 | 3.48632 | 1.230082 | 1.565 / 58 | element 5, asphere |
| 11 | -1.4478 | 0.576011 | air | asphere |
| 12 | -2.79063 | 0.402746 | 1.553 / 34.02 | element 6, asphere |
| 13 | 2.42439 | 0.4 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.367653 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -14.243409 | 1.3668E-01 | -1.06189E-01 | 7.39397E-02 | -2.40283E-02 | 0 | 0 |
| 3 | -50 | 1.18967E-02 | -7.32733E-03 | 1.90788E-03 | -9.2551E-04 | 0 | 0 |
| 4 | 3.409103 | 7.5031E-02 | -3.70211E-02 | -1.39683E-02 | 1.27219E-02 | 0 | 0 |
| 5 | 5.221734 | 9.46718E-03 | -3.9247E-03 | -3.55149E-02 | 1.75827E-02 | 0 | 0 |
| 6 | -47.982482 | -7.34242E-02 | -3.0447E-02 | -1.68824E-02 | 6.38014E-03 | 0 | 0 |
| 7 | -14.192989 | -3.57153E-02 | -1.33749E-02 | 4.35743E-03 | 5.00149E-04 | 0 | 0 |
| 8 | 50 | -2.34028E-02 | 6.50638E-03 | 9.23617E-04 | -6.36186E-04 | 0 | 0 |
| 9 | -50 | -3.92451E-02 | -4.21034E-04 | 2.23932E-03 | -1.23239E-03 | 0 | 0 |
| 10 | -41.048747 | -3.34677E-02 | -7.52133E-04 | -6.50117E-05 | -4.05581E-07 | -1.14897E-05 | -4.90373E-05 |
| 11 | -1.750934 | -5.37902E-03 | -4.698E-03 | 5.35571E-04 | 1.32568E-04 | 4.29228E-06 | -1.46198E-06 |
| 12 | 0.000941 | -8.7247E-03 | 3.30683E-03 | 3.28421E-04 | -1.60032E-06 | -2.37251E-05 | 2.44094E-06 |
| 13 | -9.034385 | -1.3908E-02 | 7.04084E-04 | 4.0757E-05 | -7.95963E-06 | 5.42951E-08 | 1.85764E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.85491 | mm | 0.0154 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.44424 | mm | 0.0436 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -100 | mm | 0.8 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -37.1906 | mm | 0.298 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.30576 | mm | 0.0584 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.9838 | mm | 0.0159 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.27169 | mm | 0.0182 | printed | TABLE-US-00012 or the text next to it |
| ih | image height of the chief ray, magnitude | 45 deg | 3.913 | mm | 0.0783 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, conic constants, aspheric terms, wavelength.
