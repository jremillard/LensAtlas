# Large eyepiece for both eyes in a night-vision periscope, f 40 mm, f/0.42, system 1

- lens: US5239411A/system-1
- source: US5239411A
- example: System 1, table 1, in text.md
- type: eyepiece
- elements: 5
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
| 1 | 91.676 | 27.873 | 1.5168 / 64.17 |  |
| 2 | -93.116 | 0.734 | air |  |
| 3 | -91.154 | 3.41 | 1.80518 / 25.43 |  |
| 4 | 1581.437 | 0.836 | air |  |
| 5 | 74.086 | 57.927 | 1.80518 / 25.43 |  |
| 6 | infinity | 0.294 | air |  |
| 7 | 30.337 | 18.201 | 1.80318 / 46.38 |  |
| 8 | -53.147 | 16.274 | 1.84666 / 23.83 |  |
| 9 | infinity | 1.802 | air | rear surface |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 40 | mm | 0.35 | printed | text, "F about 40 mm" |
| f20 | focal length | of the first lens alone, in units of the focal length of the whole | 2.34 |  | 0.03 | printed | table 5, lens 20 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the eyes to the tube, so the light goes backward: the "object" is the picture
  that the eyes see 2 m away, and the image plane is the screen of the tube.
- The screen of the tube is 1.80 mm behind the last surface; this is calculated, the table does not
  print it.
- The text gives the distance of the seen picture as close to 2 m.
- The image height is half of the screen of 30 mm.
- Column "thickness" is the space behind the surface of the same row; so the focal lengths of the
  single lenses in table 5 come out right.
- The table was read by an AI from the text of the patent and traced before it was taken.
