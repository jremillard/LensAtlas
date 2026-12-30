# Inspection microscope for one eye with a large exit pupil, 4 times

- lens: US5191470A/magnification-4
- source: US5191470A
- example: Optical Prescription I, in text.md
- type: microscope system
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 4.0
- wavelength_um: 0.5876
- reading: AI

## Description

A microscope for looking at parts from some distance, by Hughes Aircraft. An objective makes a
picture on a glass plate with a scale, and an eyepiece shows it to the eye. The bundle of light that
leaves it is 25 mm wide, so the eye can move and see around raised details.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The patent gives lengths in inches. They were multiplied by 25.4 here.

## System

- Object at a distance of 133.0839 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 564.36768 | 12.7 | 1.72000/50.41 | LAK10 |
| 2 | -174.741332 | 1.27 | air |  |
| 3 | 87.389462 | 15.24 | 1.72000/50.41 | LAK10 |
| 4 | 384.127248 | 1.27 | air |  |
| 5 | 35.523932 | 25.4 | 1.62041/60.33 | SK16 |
| 6 | -188.465968 | 5.08 | 1.69895/30.07 | SF15 |
| 7 | 18.83283 | 21.59 | air |  |
| 8 | -26.05786 | 5.08 | 1.62004/36.37 | F2 |
| 9 | 51.38039 | 25.4 | 1.67790/55.20 | LAKN12 |
| 10 | -41.91 | 1.27 | air |  |
| 11 | 232.36809 | 15.24 | 1.67790/55.20 | LAKN12 |
| 12 | -112.804956 | 2.54 | air |  |
| 13 | infinity | 130.081528 | 1.57250/57.55 | BAK1 |
| 14 | infinity | 17.47901 | air |  |
| 15 | infinity | 1.016 | 1.51680/64.17 | BK7, reticle: the first picture lies on its front |
| 16 | infinity | 21.753068 | air |  |
| 17 | 232.36809 | 26.67 | 1.69895/30.07 | SF15 |
| 18 | -41.91 | 5.08 | 1.84666/23.83 | SF57 |
| 19 | 51.38039 | 36.83 | 1.74400/44.77 | LAFN2 |
| 20 | -87.389462 | 1.27 | air |  |
| 21 | 67.405758 | 22.86 | 1.74400/44.77 | LAFN2 |
| 22 | 384.127248 | 68.58 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| visual_magnification | angle under which the eye sees the object, over the angle of the object at 254 mm (10 inches) |  | 4 |  | 0.08 | printed | text |

## Printed but not compared

- Exit pupil diameter of about 1 inch at 2.7 inches behind the eyepiece.

## Notes

- Object distance: not printed. It was calculated from the place of the scale: the object is sharp
  on it.
- The patent gives glass names only. Index and Abbe number are from the Schott catalog.
- The calculated value is 4.063 times.
- Image: at infinity, for a relaxed eye. The last thickness is the distance to the eye, 2.7 inches
  in the text.
- The table was read by an AI from the text of the patent and traced before it was taken.
