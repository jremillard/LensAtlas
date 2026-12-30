# Viewfinder with relay lens for a single-lens reflex camera, 11 elements

- lens: US5166718A/numerical-example
- source: US5166718A
- example: numerical example in text.md
- type: viewfinder
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

The finder of a single-lens reflex camera by Canon Kabushiki Kaisha from the patent "Finder optical
system". A field lens and a prism (here a plane plate) follow the focusing screen, a relay lens of
five lenses makes a second image 1.25 times as large, and an eyepiece of four lenses shows it to the
eye. The three mirrors are left out.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 0.5 from surface 1.
- Stop: surface 23.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | 1.51633 / 64.1 | element 1 |
| 2 | -20 | 1.5 | air |  |
| 3 | infinity | 28 | 1.51633 / 64.1 | element 2 |
| 4 | infinity | 1.5 | air |  |
| 5 | 37.4745 | 2.2 | 1.7725 / 49.6 | element 3 |
| 6 | -33.581 | 0.15 | air |  |
| 7 | 6.175 | 2.5 | 1.6968 / 55.5 | element 4 |
| 8 | 5.047 | 4.2 | air |  |
| 9 | -5.6973 | 0.8 | 1.84666 / 23.9 | element 5 |
| 10 | 8697.76 | 0.6 | air |  |
| 11 | -28.6573 | 3.9 | 1.62299 / 58.2 | element 6 |
| 12 | -8.2537 | 0.15 | air |  |
| 13 | 51.1909 | 3.8 | 1.7725 / 49.6 | element 7 |
| 14 | -17.32 | 39.33 | air |  |
| 15 | infinity | 26.44 | air |  |
| 16 | 76.078 | 3.4 | 1.6968 / 55.5 | element 8 |
| 17 | -36.474 | 0.15 | air |  |
| 18 | 23.464 | 3.2 | 1.60311 / 60.7 | element 9 |
| 19 | 163.09 | 0.15 | air |  |
| 20 | 13.366 | 5.7 | 1.60311 / 60.7 | element 10 |
| 21 | -49.852 | 1 | 1.72825 / 28.5 | element 11 |
| 22 | 9.368 | 18 | air |  |
| 23 | infinity | 0 | air | stop |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_field | focal length of the field lens | surfaces 1 to 2 | 38.735 | mm | 0.01 | printed | numerical example in text.md |
| f_relay | focal length of the secondary image forming lens | surfaces 5 to 14 | 21.662 | mm | 0.01 | printed | numerical example in text.md |
| f_eye | focal length of the eyepiece | surfaces 16 to 22 | 20.52 | mm | 0.01 | printed | numerical example in text.md |
| m_relay | magnification of the second image, absolute value | object 0.5 mm in front of surface 1, surfaces 1 to 14 | 1.25 |  | 0.006 | printed | numerical example in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table begins with surface 0, the focusing screen, 0.5 in front of the field lens; it is the
  object here, and the numbers of the surfaces are those of the patent.
- Surface 15 is the second image plane; the calculated image lies 0.17 mm behind it. Surface 23 is
  the eye.
- With the printed numbers the light leaves with -1.4 dioptres.
- The table was read by an AI from the text of the patent and traced before it was taken.
