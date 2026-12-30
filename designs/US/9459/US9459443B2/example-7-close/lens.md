# Endoscope objective, 7 elements, 0.997 mm, f/3.79

- lens: US9459443B2/example-7-close
- source: US9459443B2
- example: Example 7, close observation, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.997
- f_number: 3.79
- half_field_deg: 65.25
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus from the patent "Endoscopic objective optical system and imaging
apparatus". It has 7 elements with spherical surfaces only. The focal length is 0.997 mm at f/3.79,
with a half field of 65.25 degrees. It is focused on near objects by changing one part: in normal
observation a lens stands at surfaces 10 and 11, which is only air in close observation.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 5.3 from surface 1.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 65.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.6131 | 1.883 / 40.76 |  |
| 2 | 1.7879 | 0.6897 | air |  |
| 3 | infinity | 0.5749 | air | field stop or flare stop |
| 4 | infinity | 0.9196 | 1.518 / 75.00 | plane plate |
| 5 | infinity | 0.3832 | air |  |
| 6 | -6.8635 | 0.4598 | 1.883 |  |
| 7 | 3.5076 | 0.3832 | air |  |
| 8 | -35.3125 | 0.751 | 1.92286 |  |
| 9 | -3.0759 | 0.5044 | air |  |
| 10 | infinity | 0.4598 | air |  |
| 11 | infinity | 1.4035 | air |  |
| 12 | infinity | 0.1533 | air | stop |
| 13 | -10.885 | 0.9043 | 1.53172 / 48.84 |  |
| 14 | -1.7164 | 0.3832 | 2.0033 / 28.27 |  |
| 15 | -2.2765 | 0.0766 | air |  |
| 16 | 5.5291 | 0.9196 | 1.48749 / 70.23 |  |
| 17 | -2.1547 | 0.4598 | 1.92286 / 18.90 |  |
| 18 | -3.7217 | 0.7231 | air |  |
| 19 | infinity | 0.046 | air | field stop or flare stop |
| 20 | infinity | 0.0506 | 1.53 / 56.00 | plane plate |
| 21 | infinity | 5.5298 | 1.72916 / 54.68 | plane plate |
| 22 | infinity | 0.0153 | 1.51 / 64.00 | plane plate |
| 23 | infinity | 0.7663 | 1.61062 / 50.49 | plane plate |
| 24 | infinity | 0.3065 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.997 | mm | 0.00399 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent fills the space between the two changing surfaces with glass for normal observation and
  with air for close observation. LensAtlas has one file for each.
- The patent prints an image height of 0.959 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
