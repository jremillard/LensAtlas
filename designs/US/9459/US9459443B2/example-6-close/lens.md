# Endoscope objective, 8 elements, 0.978 mm, f/3.761

- lens: US9459443B2/example-6-close
- source: US9459443B2
- example: Example 6, close observation, in text.md
- type: endoscope objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.978
- f_number: 3.761
- half_field_deg: 82.3
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus from the patent "Endoscopic objective optical system and imaging
apparatus". It has 8 elements with spherical surfaces only. The focal length is 0.978 mm at f/3.761,
with a half field of 82.3 degrees. It is focused on near objects by changing one part: in normal
observation a lens stands at surfaces 10 and 11, which is only air in close observation.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 4.6 from surface 1.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 82.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.6561 | 1.883 / 40.76 |  |
| 2 | 1.922 | 0.7557 | air |  |
| 3 | infinity | 0.0492 | air | field stop or flare stop |
| 4 | infinity | 0.9841 | 1.518 / 75.00 | plane plate |
| 5 | infinity | 0.1698 | air |  |
| 6 | -5.6263 | 0.3856 | 1.883 / 40.76 |  |
| 7 | 3.396 | 0.3075 | air |  |
| 8 | 93.7165 | 0.7666 | 1.92286 / 18.90 |  |
| 9 | -3.7545 | 0.7132 | air |  |
| 10 | infinity | 0.492 | air |  |
| 11 | infinity | 1.5089 | air |  |
| 12 | infinity | 0.0492 | air | field stop or flare stop |
| 13 | -62.703 | 0.8784 | 1.92286 / 18.90 |  |
| 14 | -2.8707 | 0.41 | 2.0033 / 28.27 |  |
| 15 | 8.2363 | 0.0328 | air |  |
| 16 | infinity | 0.0492 | air | stop |
| 17 | infinity | 0.7784 | 1.48749 / 70.23 |  |
| 18 | -2.3726 | 0.082 | air |  |
| 19 | 3.6087 | 1.2486 | 1.48749 / 70.23 |  |
| 20 | -1.8711 | 0.492 | 1.92286 / 18.90 |  |
| 21 | -2.9189 | 0.7786 | air |  |
| 22 | infinity | 0.0492 | air | field stop or flare stop |
| 23 | infinity | 0.0541 | 1.53 / 56.00 | plane plate |
| 24 | infinity | 5.9176 | 1.72916 / 54.68 | plane plate |
| 25 | infinity | 0.0164 | 1.51 / 64.00 | plane plate |
| 26 | infinity | 0.8201 | 1.61062 / 50.495 | plane plate |
| 27 | infinity | 0.328 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.978 | mm | 0.00391 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent fills the space between the two changing surfaces with glass for normal observation and
  with air for close observation. LensAtlas has one file for each.
- The patent prints an image height of 1.027 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
