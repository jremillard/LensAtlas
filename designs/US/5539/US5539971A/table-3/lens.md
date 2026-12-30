# Eyepiece of a disposable endoscope, two plastic lenses

- lens: US5539971A/table-3
- source: US5539971A
- example: Table 3, in text.md
- type: eyepiece
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 21.11
- wavelength_um: 0.5461
- reading: AI

## Description

The eyepiece of a throwaway endoscope: a polystyrene and an acrylic lens with a thin air gap. The
eye or a camera lens stands at the exit pupil.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm). The patent prints no Abbe number.

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 29.618094 | air | exit pupil, the eye |
| 2 | 17.0337 | 3 | 1.493795 | acrylic |
| 3 | -7.0497 | 0.223245 | air |  |
| 4 | -6.7967 | 1 | 1.595010 | polystyrene |
| 5 | -16.4367 | 19.188673 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | distance to the intermediate image |  | 19.188673 | mm | 0.08 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the intermediate image to the eye. Here it is turned around: parallel light
  enters from the eye, and all radii change their sign.
- The table calls the last plane "exit image plane". The light is parallel there, so it is the exit
  pupil.
- The focal length is calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
