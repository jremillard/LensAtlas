# Large eyepiece for both eyes in a night-vision periscope, f 40 mm, f/0.42, system 4

- lens: US5239411A/system-4
- source: US5239411A
- example: System 4, table 4, in text.md
- type: eyepiece
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

Shows the picture of an image intensifier tube to a driver of an armored vehicle at night. The lens
is so large (96 mm) that both eyes look through it at once from some distance. Extremely fast, about
f/0.42.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index and Abbe number are at the d line.

## System

- Object at a distance of 2000 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number 0.42 (printed, for an object at infinity).
- Field: image heights up to 15.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 151.561 | 24.97 | 1.5168 / 64.17 |  |
| 2 | -77.005 | 3.394 | 1.80518 / 25.43 |  |
| 3 | -352.297 | 0.578 | air |  |
| 4 | 70.928 | 19.747 | 1.85026 / 32.17 |  |
| 5 | 1192.327 | 1.685 | air |  |
| 6 | infinity | 42.456 | 1.80518 / 25.43 |  |
| 7 | infinity | 0.493 | air |  |
| 8 | 30.91 | 18.571 | 1.80318 / 46.38 |  |
| 9 | -42.799 | 14.258 | 1.84666 / 23.83 |  |
| 10 | infinity | 1.729 | air | rear surface |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 40 | mm | 0.35 | printed | text, "F about 40 mm" |
| f20 | focal length | of the first lens alone, in units of the focal length of the whole | 2.55 |  | 0.03 | printed | table 5, lens 20 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the eyes to the tube, so the light goes backward: the "object" is the picture
  that the eyes see 2 m away, and the image plane is the screen of the tube.
- The screen of the tube is 1.73 mm behind the last surface; this is calculated, the table does not
  print it.
- The text gives the distance of the seen picture as close to 2 m.
- The image height is half of the screen of 30 mm.
- Column "thickness" is the space behind the surface of the same row; so the focal lengths of the
  single lenses in table 5 come out right.
- The table was read by an AI from the text of the patent and traced before it was taken.
