# Projection lens for a television tube, 82.02 mm

- lens: US5200814A/table-5c
- source: US5200814A
- example: Table 5(C), in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 82.02
- wavelength_um: 0.5461
- reading: AI

## Description

A lens for a television set with projection from behind, by Hitachi. It throws the picture of a
bright one-color tube on a screen of 45 or 50 inches, less than 80 cm away. Weak aspheric plastic
lenses surround one strong glass lens; in some versions the glass lens is a cemented pair, for the
green tube, whose light has several colors. Cooling liquid fills the space between the last lens and
the tube, whose inner face is aspheric too. The table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the green light of the tube. The Abbe numbers are
  those of the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 790 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 78 mm
  for drawings.
- Half field: 39 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.726 | 8.874 | 1.58890 / 30.3 | asphere |
| 2 | 130.12 | 19.715 | air | asphere |
| 3 | -279.36 | 9.5 | 1.49334 / 57.9 | asphere |
| 4 | -114.17 | 0.5 | air | asphere |
| 5 | 72.267 | 28.5 | 1.62280 / 60.3 |  |
| 6 | -75 | 1.5 | 1.62399 / 36.3 |  |
| 7 | 688.79 | 9.8227 | air |  |
| 8 | 1341.8 | 7.2957 | 1.49334 / 57.9 | asphere |
| 9 | -203.97 | 27.984 | air | asphere |
| 10 | -54.748 | 3.3421 | 1.49334 / 57.9 | asphere |
| 11 | -50.132 | 12 | 1.44464 | cooling liquid |
| 12 | infinity | 13.4 | 1.53983 | front plate of the tube |
| 13 | -341.28 | 0 | air | asphere |

Materials are index / Abbe number; a number alone is the index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -15.2686 | 1.1259281E-06 | -2.5413804E-09 | 8.2202431E-13 | -7.7196306E-17 |
| 2 | 4.9164934 | -1.3574354E-06 | -7.591547E-10 | 3.8837835E-13 | -6.4454178E-17 |
| 3 | 21.13092 | 1.2714318E-06 | 7.8633122E-10 | -1.4432715E-13 | -1.1645212E-17 |
| 4 | -0.87876731 | 6.5197048E-07 | 6.4518405E-11 | 1.2614812E-13 | -4.7224879E-17 |
| 8 | -9829.5977 | 9.3400439E-07 | 1.349241E-10 | 5.9239457E-13 | -4.5415641E-16 |
| 9 | -14.516611 | 1.9059871E-06 | 2.5723243E-11 | 1.2099115E-12 | -5.7567451E-16 |
| 10 | 0.36361086 | -1.7202501E-06 | 5.6167071E-10 | -3.2185019E-13 | 1.6191711E-16 |
| 13 | 4.5813494 | -2.3355796E-07 | 1.18242E-10 | -1.4486896E-14 | 5.5873481E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 82.02 | mm | 0.33 | printed | Table 8 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The columns with index and Abbe number are pictures in the text file. They were read from the page
  of the PDF; the calculated focal length confirms them.
- Table 5(C) has no aspheric numbers of its own. The text gives it as the lens of Table 5(A) with a
  cemented pair in place of the single third lens, so the aspheres are those of Table 5(B), with the
  numbers of the surfaces behind the pair one higher.
- The patent speaks of a magnification of 9.3 on the screen; the table gives 8.70. It prints no
  F-number for this lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
