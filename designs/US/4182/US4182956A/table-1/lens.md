# Relay lens of a bar code light pen, 4 elements, 1:1, f = 33 mm

- lens: US4182956A/table-1
- source: US4182956A
- example: Table of the second embodiment
- type: relay lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 33.11
- wavelength_um: 0.5876
- reading: AI

## Description

The lens inside a pen that reads bar codes. It pictures the code at natural size on a pinhole in
front of the light detector. Two equal pairs of lenses face each other, with nearly parallel light
between them. From the patent "Optical light pen".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 18.53946 from surface 1.
- Stop: not given in the text. The middle between the two pairs is used here: 12.527 behind surface
  4.
- F-number: not given in the text. No expected value depends on it. Use F/8 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.5288 | 0.9906 | 1.785 / 26.1 |  |
| 2 | 8.40994 | 0.127 | air |  |
| 3 | 9.0424 | 2.0828 | 1.588 / 61.2 |  |
| 4 | -22.352 | 25.05456 | air |  |
| 5 | 22.352 | 2.0828 | 1.588 / 61.2 |  |
| 6 | -9.0424 | 0.127 | air |  |
| 7 | -8.40994 | 0.9906 | 1.785 / 26.1 |  |
| 8 | -14.5288 | 18.8468 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 33.11 | mm | 0.132 | printed | text before the table, "effective focal length", 1.3036 inches |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Converted from inches. The patent prints the focal length 1.3036 and the distances 0.7299 (s1) and
  0.742 (s5).
- The table starts at the detector end of the pen. The printed s5 = 0.742 inches (18.85 mm) is a
  little more than the paraxial image distance of 18.46 mm. The magnification is -0.999.
- The table was read by an AI from the text of the patent and traced before it was taken.
