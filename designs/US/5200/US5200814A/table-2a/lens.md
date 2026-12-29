# Projection lens for a television tube, 88.86 mm, F/1

- lens: US5200814A/table-2a
- source: US5200814A
- example: Table 2(A), in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- f_number: 1.0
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

- Object at a distance of 778.5 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 88.9.
- Half field: 36 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.857 | 9 | 1.49345 / 57.9 | asphere |
| 2 | 134.27 | 39 | air | asphere |
| 3 | 76.78 | 21 | 1.59149 / 61.3 |  |
| 4 | -309.25 | 21.5 | air |  |
| 5 | 413.78 | 8 | 1.49345 / 57.9 | asphere |
| 6 | -165.41 | 32.546 | air | asphere |
| 7 | -50.924 | 3.4048 | 1.49345 / 57.9 | asphere |
| 8 | -50.774 | 12 | 1.44473 | cooling liquid |
| 9 | infinity | 13.4 | 1.53994 | front plate of the tube |
| 10 | -341.28 | 0 | air | asphere |

Materials are index / Abbe number; a number alone is the index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.1641588 | 1.4528285E-07 | -3.1447001E-10 | 5.4649631E-14 | 5.8785782E-19 |
| 2 | 4.3103714 | 8.7222134E-08 | -2.4314661E-10 | 3.7769396E-14 | 3.1237086E-18 |
| 5 | -27.918533 | -1.574237E-07 | 3.5476133E-10 | 2.5419564E-13 | -1.1244196E-16 |
| 6 | 12.823207 | 8.5459834E-07 | 2.9324099E-10 | 5.6273503E-13 | -1.5608238E-16 |
| 7 | 0.39626831 | -7.2942424E-07 | 1.0023198E-09 | -3.4842929E-13 | 9.8013676E-17 |
| 10 | 4.5813494 | -2.3355796E-07 | 1.18242E-10 | -1.4486896E-14 | 5.5873481E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image behind the last surface | object at the distance above | 0 | mm | 1 | printed | the table ends at the face of the tube |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The columns with index and Abbe number are pictures in the text file. They were read from the page
  of the PDF.
- The patent speaks of a magnification of 8.4 on the screen; the table gives 7.95.
- The focal length is not printed for this lens. It comes out 88.86 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
