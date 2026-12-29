# Projection lens for a television tube, 82.23 mm

- lens: US5200814A/table-4c
- source: US5200814A
- example: Table 4(C), in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 82.23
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
| 1 | 90.546 | 8.874 | 1.58890 / 30.3 | asphere |
| 2 | 132.65 | 18.864 | air | asphere |
| 3 | -404.37 | 9.5 | 1.49334 / 57.9 | asphere |
| 4 | -119.97 | 0.5 | air | asphere |
| 5 | 80.34 | 26.5 | 1.62280 / 60.03 |  |
| 6 | -75 | 2 | 1.62399 / 36.3 |  |
| 7 | infinity | 12.631 | air |  |
| 8 | 413.98 | 7.2957 | 1.49334 / 57.9 | asphere |
| 9 | -301.02 | 27.771 | air | asphere |
| 10 | -52.122 | 3.3421 | 1.49334 / 57.9 | asphere |
| 11 | -50.132 | 12 | 1.44464 | cooling liquid |
| 12 | infinity | 13.4 | 1.53983 | front plate of the tube |
| 13 | -341.28 | 0 | air | asphere |

Materials are index / Abbe number; a number alone is the index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -16.189407 | 1.1498669E-06 | -2.4753948E-09 | 8.1308045E-13 | -8.0043502E-17 |
| 2 | 5.1602704 | -8.7814749E-07 | -8.8572238E-10 | 4.2383561E-13 | -6.9523697E-17 |
| 3 | 32.446014 | 1.2892306E-06 | 5.4255156E-10 | -1.2512788E-13 | -4.4846432E-18 |
| 4 | -0.97792351 | 5.5951091E-07 | -8.8977145E-11 | 1.400104E-13 | -3.7519788E-17 |
| 8 | -8.4842262 | 1.3331337E-06 | -2.5093905E-10 | 1.1400195E-12 | -6.9844876E-16 |
| 9 | -12.595605 | 2.220997E-06 | 1.4163943E-11 | 1.2598403E-12 | -6.8300968E-16 |
| 10 | 0.43685383 | -2.2490422E-06 | 2.1655113E-09 | -1.6291118E-12 | 6.570964E-16 |
| 13 | 4.5813494 | -2.3355796E-07 | 1.18242E-10 | -1.4486896E-14 | 5.5873481E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 82.23 | mm | 0.33 | printed | Table 8 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The columns with index and Abbe number are pictures in the text file. They were read from the page
  of the PDF; the calculated focal length confirms them.
- Table 4(C) has no aspheric numbers of its own. The text gives it as the lens of Table 4(A) with a
  cemented pair in place of the single third lens, so the aspheres are those of Table 4(B), with the
  numbers of the surfaces behind the pair one higher.
- The patent speaks of a magnification of 9.3 on the screen; the table gives 8.64. It prints no
  F-number for this lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
