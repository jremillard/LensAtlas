# Electronic viewfinder with a relay lens in front of the eyepiece

- lens: US6515797B2/embodiment-1
- source: US6515797B2
- example: Embodiment 1 in text.md
- type: viewfinder
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 15.789
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Canon with two ways: the user sees either the scene through a simple optical finder
or a tiny display. This is the way of the display. A small lens group in front of the eyepiece
magnifies it first; its first part is a prism with curved faces, that folds the light.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at the d line, as printed.

## System

- Object at a distance of 0.417 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. For drawings use an eye pupil of 3 mm.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -50 | 11 | 1.492 / 57 | prism of the relay lens |
| 2 | -16 | 0.5 | air |  |
| 3 | -100 | 2 | 1.492 / 57 | relay lens |
| 4 | -14 | 12 | air |  |
| 5 | 477 | 2.5 | 1.492 / 57 | eyepiece |
| 6 | -16.8 | 20 | air |  |
| 7 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_r | focal length of the relay lens | surfaces 1 to 4 | 18.41 | mm | 0.0736 | printed | table in text.md |
| f_e | focal length of the eyepiece | surfaces 5 and 6 | 33.06 | mm | 0.132 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance of the display (the object) is not printed. It was chosen so that parallel light
  leaves the eyepiece.
- The last thickness, 20 mm to the eye, is only for drawings.
- The text calls the focal length of the eyepiece f_e and, in the table, f_θ.
- The mirror that brings the display into the way of the light is left out, as in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
