# Viewfinder with real image

- lens: US6072630A/embodiment-1
- source: US6072630A
- example: TABLES 1, 2 and 8 in text.md
- type: telescope
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Optical system for observing
equipment having image vibration compensation system". It has 8 elements and 3 aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 mm for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the pupil of the eye lies there.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.633 | 3.99 | 1.51633 / 64.1 | element 1 |
| 2 | -85.349 | 1.42 | air |  |
| 3 | -79.717 | 3 | 1.60342 / 38 | element 2 |
| 4 | 108.664 | 22.54 | air |  |
| 5 | 62.9 | 4 | 1.49176 / 57.4 | element 3 |
| 6 | -252.509 | 20 | air | asphere |
| 7 | infinity | 34 | 1.56883 / 56.3 | prism |
| 8 | infinity | 2 | air |  |
| 9 | infinity | 32 | 1.56883 / 56.3 | prism |
| 10 | infinity | 7.71 | air |  |
| 11 | -25.818 | 4 | 1.49176 / 57.4 | element 4 |
| 12 | 154.98 | 14.56 | air | asphere |
| 13 | 23.936 | 6.77 | 1.49176 / 57.4 | element 5 |
| 14 | -10.075 | 0.7 | air | asphere |
| 15 | -11.19 | 2 | 1.58547 / 29.9 | element 6 |
| 16 | 25.294 | 0.2 | air |  |
| 17 | 24.157 | 6.2 | 1.49176 / 57.4 | element 7 |
| 18 | -15.26 | 0.5 | air |  |
| 19 | 22.703 | 3.5 | 1.60311 / 60.7 | element 8 |
| 20 | -75.123 | 15 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 6 | 0 | 4.96E-07 | 0 |
| 12 | 0 | 7.06E-06 | -4.54E-07 |
| 14 | -1 | 4.6E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f0 | focal length of surfaces 1 to 6 |  | 93.588 | mm | 0.2 | printed | TABLE 8 in text.md |
| f1 | focal length of surfaces 1 to 2 |  | 69.301 | mm | 0.2 | printed | TABLE 8 in text.md |
| f2 | focal length of surfaces 3 to 4 |  | -75.75 | mm | 0.2 | printed | TABLE 8 in text.md |
| f3 | focal length of surfaces 5 to 6 |  | 102.83 | mm | 0.3 | printed | TABLE 8 in text.md |
| f12 | focal length of surfaces 1 to 4 |  | 514.216 | mm | 2 | printed | TABLE 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnification 7.943; the light reaches the eye with -1.00
  diopters. The picture is upside down in the calculation; the mirrors or prisms of the real finder
  turn it upright.
- This is one side of a binocular that holds the picture still: the third lens (surfaces 5 and 6)
  moves sideways against the shake of the hands.
- The two prisms that turn the picture upright are drawn as glass blocks, as in the patent.
- The distance to the eye is not printed; 15 mm is used for drawings.
- The term A4 of surface 14 is printed as +0.46 x 10^-5 here and as -0.46 x 10^-5 in the other two
  embodiments, though the eyepiece is the same in all three. One of the signs is a misprint. Taken
  as printed; the angles at the eye change by less than one percent.
- The table was read by an AI from the text of the patent and traced before it was taken.
