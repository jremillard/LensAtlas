# Eyepiece of a disposable endoscope, plastic doublet

- lens: US5412504A/table-3
- source: US5412504A
- example: Table 3, in text.md
- type: eyepiece
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 19.17
- wavelength_um: 0.5876
- reading: AI

## Description

The eyepiece of an endoscope: one cemented doublet of acrylic and polystyrene, both molded. The eye
or a camera lens stands at the exit pupil.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index and Abbe number as printed.

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 20.5 | air | exit pupil, the eye |
| 2 | 13.245 | 1 | 1.590 / 30.9 | polystyrene |
| 3 | 5.986 | 3.5 | 1.492 / 57.4 | acrylic |
| 4 | -18.921 | 18.1 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | distance to the intermediate image |  | 18.1 | mm | 0.8 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the intermediate image to the eye. Here it is turned around: parallel light
  enters from the eye, and all radii change their sign.
- The focal length is calculated.
- The printed distance of the intermediate image is 18.1. For parallel light at the eye it is 17.35
  on the axis; the doublet has a curved field and the eye can refocus.
- The table was read by an AI from the text of the patent and traced before it was taken.
