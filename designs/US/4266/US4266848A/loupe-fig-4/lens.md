# Night vision eyepiece, 5 elements, 100 mm

- lens: US4266848A/loupe-fig-4
- source: US4266848A
- example: loupe of FIG. 4, in text.md
- type: eyepiece
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- half_field_deg: 25
- wavelength_um: 0.5461
- reading: AI

## Description

The eyepiece of night vision glasses, by Rodenstock. Through it the eye looks at the curved rear
face of an image amplifier. It takes out the bending of straight lines that the objective made. The
scale is a focal length of 100. The table starts at the eye here; the patent starts at the
amplifier.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.16 | 13.56 | 1.6940 / 54.47 |  |
| 2 | -175.11 | 3.01 | 1.6241 / 36.11 |  |
| 3 | 51.16 | 16.72 | air |  |
| 4 | 64.87 | 15.07 | 1.5187 / 63.96 |  |
| 5 | -198.61 | 21.7 | air |  |
| 6 | -43.83 | 4.52 | 1.6241 / 36.11 |  |
| 7 | 984.72 | 0.34 | air |  |
| 8 | 74.65 | 19.22 | 1.6940 / 54.47 |  |
| 9 | -235.2 | 33.33 | air |  |
| 10 | -150.73 | 0 | air | rear face of the image amplifier, image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | text.md, loupe of FIG. 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the values for a focal length of 100. The real one is 25 mm.
- The table is turned round here, so that the light starts at the eye.
- The table was read by an AI from the text of the patent and traced before it was taken.
