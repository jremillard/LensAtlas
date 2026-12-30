# Night vision goggle eyepiece, 12 elements, 26.6 mm

- lens: US4463252A/eyepiece-and-collimator
- source: US4463252A
- example: TABLES II and III, in text.md
- type: eyepiece
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 20
- wavelength_um: 0.546
- reading: AI

## Description

The viewing side of a night vision goggle, by Baird, from the eye to the screen of the image
intensifier tube. A collimator behind the screen makes parallel light. A splitter with mirrors sends
half of it to each eye through a small relay telescope with a folding mirror and an image in the
middle. So one tube serves both eyes, and the picture is upright and as large as the scene.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546 nm. The table also has it at 480 and 643 nm.

## System

- Object at infinity.
- Stop: 13.8 in front of surface 1.
- Entrance pupil diameter 10.
- Half field: 20 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.555809 | 4.1 | 1.591420 | L_7 |
| 2 | -10.947386 | 0.980942 | 1.761670 | L_8 |
| 3 | -26.213006 | 0.39238 | air |  |
| 4 | 19.12631 | 5.5 | 1.716160 | L_9 |
| 5 | 55.321973 | 12.453708 | air |  |
| 6 | infinity | 14 | air | place of the folding mirror |
| 7 | -26.213006 | 3 | 1.609940 | L_10 |
| 8 | -13.309553 | 0.7 | air |  |
| 9 | 26.213006 | 0.981 | 1.761670 | L_11 |
| 10 | 10.947386 | 4.1 | 1.591420 | L_12 |
| 11 | -30.555809 | 12 | air |  |
| 12 | 36.321371 | 4.6 | 1.578300 | L_13 |
| 13 | -35.508841 | 1.9494 | 1.949400 | L_14 |
| 14 | 399.999996 | 0.475 | air |  |
| 15 | 21.462911 | 6.5 | 1.609940 | L_15 |
| 16 | 40.817992 | 1.71 | 1.710000 | L_16 |
| 17 | 122.38404 | 11.6 | air |  |
| 18 | 23.317088 | 5.1 | 1.622860 | L_17 |
| 19 | -76.405867 | 1.82 | air |  |
| 20 | -25.679215 | 1.5 | 1.500000 | L_18 |
| 21 | 67.006164 | 6.009971 | air |  |
| 22 | -14.388489 | 0 | air | hollow rear face of the fiber window, image |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image of parallel light |  | 0 | mm | 0.05 | printed | the screen lies at R29, TABLE II in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Correction: d13 is printed as 5.009971. Used here: 6.009971. With it the paraxial image of
  parallel light falls on the screen (6.02 mm), and the path difference on the axis is 0.6 waves.
- The light goes straight on at the folding mirror and at the splitter here.
- The focal length is 26.6 mm. It is printed for the objective, and the magnification of the goggle
  is printed as 1.
- The signs of the radii 2, 5, 10 and 15 are missing in the tables. The claims have them: negative.
- The distance of 12 mm between eyepiece and collimator is not the same for all users: it changes
  with the distance of the eyes. The light is parallel there.
- The table was read by an AI from the text of the patent and traced before it was taken.
