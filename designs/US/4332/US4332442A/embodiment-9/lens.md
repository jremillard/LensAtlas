# Optical disc lens, 4 elements, 1 mm

- lens: US4332442A/embodiment-9
- source: US4332442A
- example: Embodiment 9 in text.md
- type: optical disc lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- magnification: 0.0541
- wavelength_um: 0.5876
- reading: AI

## Description

An optical disc lens by Olympus Optical Co., Ltd. from the patent "Reproducing objective for video
disks". It has 4 elements with spherical surfaces only. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 18.0367 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 0.9.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.4705 | 0.2306 | 1.49819 / 57.8 | element 1 |
| 2 | -2.381 | 0.0922 | air |  |
| 3 | -1.1846 | 0.2075 | 1.49819 / 57.8 | element 2 |
| 4 | -2.4965 | 0.8647 | air |  |
| 5 | 2.381 | 0.2306 | 1.49819 / 57.8 | element 3 |
| 6 | -2.4705 | 0.0115 | air |  |
| 7 | 0.7225 | 0.1729 | 1.77861 / 25.71 | element 4 |
| 8 | 1.7879 | 0.6304336 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 9 in text.md |
| f_element1 | focal length of element 1 in air |  | 2.473 | mm | 0.009892 | printed | Embodiment 9 in text.md |
| f_element2 | focal length of element 2 in air |  | -4.776 | mm | 0.019104 | printed | Embodiment 9 in text.md |
| f_element3 | focal length of element 3 in air |  | 2.473 | mm | 0.009892 | printed | Embodiment 9 in text.md |
| f_element4 | focal length of element 4 in air |  | 1.454 | mm | 0.005816 | printed | Embodiment 9 in text.md |
| image_air | distance from the last surface to the image in air (working distance 0.531 plus the disc of 0.15 with index 1.5) |  | 0.631 | mm | 0.003 | printed | Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the space behind surface 2 is printed as 0.9022 and taken as 0.0922, as in
  embodiments 8 and 10. The focal length is then 1.0001 (as printed: 1.609), and the printed working
  distance follows.
- Object distance: calculated from the printed magnification, 1/18.5, like the distance of the
  image.
- The patent adds a disc 0.15 thick with index 1.50 in front of the image. It is not in the table;
  the image distance here is in air.
- The table was read by an AI from the text of the patent and traced before it was taken.
