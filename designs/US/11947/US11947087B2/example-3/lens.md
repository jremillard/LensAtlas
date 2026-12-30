# Miniature camera lens, 5 elements, 3.63 mm, f/1.8

- lens: US11947087B2/example-3
- source: US11947087B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.63
- f_number: 1.8
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens including
five lenses of +-0+- refractive powers". It has 5 elements and 10 aspheric surfaces. The focal
length is 3.63 mm at f/1.8, with a half field of 38.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 1.8 (focal length divided by entrance pupil diameter).
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.3576 | air | stop |
| 2 | 1.3712 | 0.6187 | 1.544 / 55.86 | element 1, asphere |
| 3 | 3.2598 | 0.0408 | air | asphere |
| 4 | 3.0691 | 0.205 | 1.671 / 19.48 | element 2, asphere |
| 5 | 2.5432 | 0.3584 | air | asphere |
| 6 | infinity | 0.3856 | 1.535 / 55.66 | element 3, asphere |
| 7 | infinity | 0.3673 | air | asphere |
| 8 | -4.4872 | 0.5615 | 1.544 / 55.86 | element 4, asphere |
| 9 | -1.1532 | 0.203 | air | asphere |
| 10 | 11.6591 | 0.4437 | 1.535 / 55.66 | element 5, asphere |
| 11 | 1.0983 | 0.4 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.20 | filter or cover glass |
| 13 | infinity | 0.5145 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.08383528 | -1.89499E-02 | 2.929541E-01 | -2.344762E+00 | 1.015402E+01 | -2.619725E+01 | 4.116742E+01 | -3.870242E+01 | 1.997579E+01 | -4.365525E+00 |
| 3 | 0.5159893 | -3.616493E-01 | -1.553735E+00 | 1.557759E+01 | -6.075976E+01 | 1.399965E+02 | -2.025015E+02 | 1.798641E+02 | -8.952364E+01 | 1.909439E+01 |
| 4 | 1.066306 | -4.480912E-01 | -1.458195E+00 | 1.680218E+01 | -6.541353E+01 | 1.482942E+02 | -2.100304E+02 | 1.821384E+02 | -8.800716E+01 | 1.804471E+01 |
| 5 | -0.9814557 | 1.629409E-02 | -2.909055E+00 | 2.832357E+01 | -1.408133E+02 | 4.376881E+02 | -8.694893E+02 | 1.07127E+03 | -7.449257E+02 | 2.236398E+02 |
| 6 | -1 | -4.668614E-02 | -1.922501E+00 | 1.318006E+01 | -5.577081E+01 | 1.492152E+02 | -2.538363E+02 | 2.662811E+02 | -1.576897E+02 | 4.083573E+01 |
| 7 | -1 | -1.219317E-01 | -8.431598E-02 | -3.223502E-01 | 2.187057E+00 | -6.304358E+00 | 1.034338E+01 | -9.963075E+00 | 5.244292E+00 | -1.142116E+00 |
| 8 | 0 | 7.516854E-02 | -4.593756E-01 | 1.082866E+00 | -2.183614E+00 | 3.037362E+00 | -2.777325E+00 | 1.576681E+00 | -4.958395E-01 | 6.58E-02 |
| 9 | -2.30278 | 7.646362E-02 | -2.902381E-01 | 4.568366E-01 | -4.828303E-01 | 3.356138E-01 | -1.188046E-01 | 7.756817E-03 | 6.155387E-03 | -1.191835E-03 |
| 10 | 21.71846 | -3.39241E-01 | 1.974353E-01 | -2.791666E-02 | -2.545613E-02 | 1.88136E-02 | -6.299714E-03 | 1.181492E-03 | -1.183193E-04 | 4.90714E-06 |
| 11 | -5.799983 | -2.115185E-01 | 1.823209E-01 | -1.195869E-01 | 5.527455E-02 | -1.747832E-02 | 3.617663E-03 | -4.603568E-04 | 3.216932E-05 | -9.261991E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.63 | mm | 0.0145 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 85 percent of the aperture meet within 1.2 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, 18, 19.
- Field: the patent also prints the image height 2.93 mm.
