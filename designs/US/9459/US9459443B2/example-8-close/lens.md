# Endoscope objective, 8 elements, 0.989 mm, f/3.771

- lens: US9459443B2/example-8-close
- source: US9459443B2
- example: Example 8, close observation, in text.md
- type: endoscope objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.989
- f_number: 3.771
- half_field_deg: 67.65
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus from the patent "Endoscopic objective optical system and imaging
apparatus". It has 8 elements with spherical surfaces only. The focal length is 0.989 mm at f/3.771,
with a half field of 67.65 degrees. It is focused on near objects by changing one part: in normal
observation a lens stands at surfaces 9 and 10, which is only air in close observation.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 4.8 from surface 1.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 67.65 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.611 | 1.883 / 40.76 |  |
| 2 | 1.7735 | 0.7027 | air |  |
| 3 | infinity | 0.8554 | air | field stop or flare stop |
| 4 | -4.9355 | 0.5652 | 1.883 / 40.76 |  |
| 5 | 6.8999 | 0.1375 | air |  |
| 6 | infinity | 0.2139 | air | field stop or flare stop |
| 7 | infinity | 0.6568 | 1.92286 / 18.90 |  |
| 8 | -4.3352 | 0.2291 | air |  |
| 9 | infinity | 1.222 | air |  |
| 10 | infinity | 0.1375 | air |  |
| 11 | infinity | 0.9165 | 1.518 / 75.00 | plane plate |
| 12 | infinity | 0.0458 | air |  |
| 13 | infinity | 0.9013 | air | field stop or flare stop |
| 14 | infinity | 0.0458 | air | field stop or flare stop |
| 15 | infinity | 1.1915 | 1.69895 / 30.13 |  |
| 16 | -1.6925 | 0.3819 | 1.883 / 40.76 |  |
| 17 | infinity | 0.0458 | air |  |
| 18 | infinity | 0 | air | stop |
| 19 | infinity | 0.9318 | 1.48749 / 70.23 |  |
| 20 | -2.5754 | 0.0153 | air |  |
| 21 | infinity | 0.0611 | air | field stop or flare stop |
| 22 | 5.2685 | 1.054 | 1.48749 / 70.23 |  |
| 23 | -1.8987 | 0.4583 | 1.92286 / 18.90 |  |
| 24 | -2.9955 | 0.8821 | air |  |
| 25 | infinity | 0.0458 | air | field stop or flare stop |
| 26 | infinity | 0.0504 | 1.53 / 56.00 | plane plate |
| 27 | infinity | 1.5489 | 1.72916 / 54.68 | plane plate |
| 28 | infinity | 0.0215 | 1.51 / 64.00 | plane plate |
| 29 | infinity | 3.8647 | 1.72916 / 54.68 | plane plate |
| 30 | infinity | 1.2474 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.989 | mm | 0.00396 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent fills the space between the two changing surfaces with glass for normal observation and
  with air for close observation. LensAtlas has one file for each.
- The patent prints an image height of 0.956 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
