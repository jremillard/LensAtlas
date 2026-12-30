# Folded polarizing eyepiece for a head-mounted display, example 1, 12 mm

- lens: US6519090B2/example-1
- source: US6519090B2
- example: First Embodiment in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12
- wavelength_um: 0.5876
- reading: AI

## Description

A very flat eyepiece by Minolta that brings the picture of a small transmitting display to the eye.
Polarizing films and quarter-wave plates make the light pass the space between two lenses three
times: it is reflected once by a reflecting polarizer and once by a half mirror. Such eyepieces are
now called pancake lenses. The table follows the light from the eye to the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 3 mm
  for drawings.
- Field: not given in the text.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 14 | air | stop, pupil of the eye |
| 2 | even asphere | 28.807 | 1.047 | 1.4914 | asphere |
| 3 | sphere | infinity | 0.1 | 1.5834 | polarizing film |
| 4 | sphere | infinity | 0.1 | 1.5834 | reflecting polarizer |
| 5 | sphere | infinity | 0.2 | 1.5834 | quarter-wave plate |
| 6 | sphere | infinity | 3.718 | air |  |
| 7 | sphere | -25.05 | -3.718 | mirror | half mirror on the front of lens 2 |
| 8 | sphere | infinity | -0.2 | 1.5834 | quarter-wave plate, second pass |
| 9 | sphere | infinity | -0.1 | 1.5834 | reflecting polarizer, second pass |
| 10 | sphere | infinity | 0.1 | mirror | reflecting polarizer, reflection |
| 11 | sphere | infinity | 0.2 | 1.5834 | quarter-wave plate, third pass |
| 12 | sphere | infinity | 3.718 | air |  |
| 13 | sphere | -25.05 | 2 | 1.6204 | half mirror, passed |
| 14 | sphere | 34.495 | 1 | air |  |
| 15 | sphere | infinity | 0.2 | 1.5834 | quarter-wave plate |
| 16 | sphere | infinity | 0.1 | 1.5834 | polarizing film |
| 17 | sphere | infinity | 0.1009188 | air | to the display |
| 18 | sphere | infinity |  |  | image |

Materials are the refractive index at the d line. A mirror sends the light back into the material in
front of it. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -4.67579509E-06 | 2.19842638E-06 | -6.5283516E-08 | 6.5296445E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| half_mirror | radius of the half mirror, surfaces 7 and 13 are the same face |  | -25.05 | mm | 0.001 | printed | r12 of the table, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The mirror face, surface 7, is printed with the radius 25.050 and taken as -25.050. It is the same
  face as surface 13, which has -25.050; with the printed sign no picture is formed.
- The patent does not print the focal length. The tables give 12.0003 mm and 11.9998 mm for the two
  examples, a round number, and the light from the whole pupil comes together within a hundredth of
  a wavelength. That proves both tables.
- Surfaces 8 to 12 are the plane films that are passed again after the first mirror. They are listed
  in the order of the patent.
- The display lies 0.10 mm behind the last film by calculation. The patent does not print this
  distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
