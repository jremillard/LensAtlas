# Projection lens for a television tube, 82.18 mm

- lens: US5200814A/table-3c
- source: US5200814A
- example: Table 3(C), in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 82.18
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
| 1 | 90.538 | 8.874 | 1.58890 / 30.3 | asphere |
| 2 | 132.56 | 18.89 | air | asphere |
| 3 | -395.96 | 9.5 | 1.49334 / 57.9 | asphere |
| 4 | -121.26 | 0.5 | air | asphere |
| 5 | 80.34 | 27 | 1.62280 / 60.03 |  |
| 6 | -75 | 1.5 | 1.62399 / 36.3 |  |
| 7 | -7000 | 12.692 | air |  |
| 8 | 409.26 | 7.2957 | 1.49334 / 57.9 | asphere |
| 9 | -305.62 | 27.911 | air | asphere |
| 10 | -52.317 | 3.3421 | 1.49334 / 57.9 | asphere |
| 11 | -50.132 | 12 | 1.44464 | cooling liquid |
| 12 | infinity | 13.4 | 1.53983 | front plate of the tube |
| 13 | -341.28 | 0 | air | asphere |

Materials are index / Abbe number; a number alone is the index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -16.197183 | 1.149117E-06 | -2.4727174E-09 | 8.1388013E-13 | -8.0439262E-17 |
| 2 | 5.1115932 | -8.8967122E-07 | -8.8755521E-10 | 4.2184259E-13 | -6.7878695E-17 |
| 3 | 34.294391 | 1.2839024E-06 | 5.5437765E-10 | -1.2751304E-13 | -4.582225E-18 |
| 4 | -1.2040746 | 5.7451963E-07 | -9.2368711E-11 | 1.411976E-13 | -3.8408993E-17 |
| 8 | -124.71466 | 1.4982927E-06 | -2.4047198E-10 | 1.0682642E-12 | -6.6120374E-16 |
| 9 | -34.169188 | 2.1471051E-06 | -1.3431777E-11 | 1.2647815E-12 | -6.7387725E-16 |
| 10 | 0.44327094 | -2.1713278E-06 | 1.999473E-09 | -1.4895256E-12 | 6.0904636E-16 |
| 13 | 4.5813494 | -2.3355796E-07 | 1.18242E-10 | -1.4486896E-14 | 5.5873481E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 82.18 | mm | 0.33 | printed | Table 8 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The columns with index and Abbe number are pictures in the text file. They were read from the page
  of the PDF; the calculated focal length confirms them.
- Surface 9: the patent prints AG = 1.2647815E-13. With 1.2647815E-12, as in the nearly equal lens
  of Table 4, the path difference on the axis falls from over 500 to a few wavelengths, so the
  exponent is a misprint.
- Table 3(C) has no aspheric numbers of its own. The text gives it as the lens of Table 3(A) with a
  cemented pair in place of the single third lens, so the aspheres are those of Table 3(B), with the
  numbers of the surfaces behind the pair one higher.
- The patent speaks of a magnification of 9.3 on the screen; the table gives 8.65. It prints no
  F-number for this lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
