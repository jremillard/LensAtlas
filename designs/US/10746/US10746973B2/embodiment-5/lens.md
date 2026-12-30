# Camera lens for visible and infrared light, 6 elements, 4.714 mm, f/2.4

- lens: US10746973B2/embodiment-5
- source: US10746973B2
- example: Embodiment 5, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.714
- f_number: 2.4
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens for visible and infrared light from the patent "Optical image capturing system having
six lenses, visible light image plane, and infrared light image plane" by ABILITY OPTO-ELECTRONICS
TECHNOLOGY CO. LTD.. It has 6 lens elements. A very wide lens for day and night cameras. A plate in
front of the image blocks infrared light.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 70 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.10516481 | 2 | 1.658/50.85 | glass |
| 2 | 4.084495136 | 8.628 | air |  |
| 3 | infinity | 0.2 | air | stop |
| 4 | 62.62001215 | 4.198 | 1.806/33.27 | glass |
| 5 | -5.44047608 | 0.394 | air |  |
| 6 | -4.893147528 | 2 | 2.002/19.32 | glass |
| 7 | -11.17259591 | 0.2 | air |  |
| 8 | 40.96588298 | 4.273 | 1.497/81.56 | glass |
| 9 | -9.89586665 | 0.2 | air |  |
| 10 | 10.87373192 | 4.359 | 1.497/81.56 | glass |
| 11 | -32.669358 | 0.795 | air |  |
| 12 | -14.99959297 | 2 | 2.002/19.32 | glass |
| 13 | -62.18124811 | 3.754 | air |  |
| 14 | infinity | 1.192 | 1.517/64.13 | plane-parallel plate |
| 15 | infinity | 0.808 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.714 | mm | 0.0189 | printed | lens table of Embodiment 5 in text.md |
| ih | image height of the chief ray, magnitude | 70 deg | 5 | mm | 0.1 | printed | data of Embodiment 5 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- The same lens is also meant for infrared light of 850 nm. The image plane for it is not given in
  the lens table.
- The patent prints the index without a wavelength; 1.517/64.13 and 1.497/81.56 are the values at
  the d line.
- The table was read by an AI from the text of the patent and traced before it was taken.
