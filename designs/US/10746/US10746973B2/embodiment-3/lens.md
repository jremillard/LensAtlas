# Camera lens for visible and infrared light, 6 elements, 3.97731 mm, f/1.8

- lens: US10746973B2/embodiment-3
- source: US10746973B2
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.97731
- f_number: 1.8
- half_field_deg: 80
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
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 80 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.18357163 | 2 | 2.002/19.32 | glass |
| 2 | 3.484707507 | 3.494 | air |  |
| 3 | 708.6396095 | 6.421 | 2.002/19.32 | glass |
| 4 | -85.99235034 | 0.2 | air |  |
| 5 | infinity | 0.316 | air | stop |
| 6 | -30.86236047 | 3.07 | 1.497/81.56 | glass |
| 7 | -6.871888888 | 0.2 | air |  |
| 8 | 24.4653824 | 3.623 | 1.497/81.56 | glass |
| 9 | -13.47371476 | 0.2 | air |  |
| 10 | 11.67742237 | 3.812 | 1.806/33.27 | glass |
| 11 | -67.22912907 | 0.855 | air |  |
| 12 | -17.27056372 | 8.61 | 2.002/19.32 | glass |
| 13 | -50.79940648 | 0.2 | air |  |
| 14 | infinity | 1.2 | 1.517/64.13 | plane-parallel plate |
| 15 | infinity | 0.803 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.97731 | mm | 0.0159 | printed | lens table of Embodiment 3 in text.md |
| ih | image height of the chief ray, magnitude | 80 deg | 5 | mm | 0.1 | printed | data of Embodiment 3 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Focal length: the printed focal lengths of the single lenses are also about 1 % longer than the
  table gives, most for the glass 2.002/19.32. They fit an index at a longer wavelength, near 656
  nm, not the reference wavelength of 555 nm.
- The same lens is also meant for infrared light of 850 nm. The image plane for it is not given in
  the lens table.
- The patent prints the index without a wavelength; 1.517/64.13 and 1.497/81.56 are the values at
  the d line.
- Focal length: the table gives 3.941 mm, the patent prints 3.97731.
- The table was read by an AI from the text of the patent and traced before it was taken.
