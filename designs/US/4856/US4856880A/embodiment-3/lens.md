# Camera lens, 5 elements, 100 mm, f/2.8

- lens: US4856880A/embodiment-3
- source: US4856880A
- example: Embodiment 3 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 29.7
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nikon Corporation from the patent "Photo-taking lens for an underwater camera". It
has 5 elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a half field
of 29.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | 1.33306 / 53.98 | water |
| 2 | 140.093 | 28.019 | 1.5168 / 64.12 | element 1 |
| 3 | 87.536 | 126.087 | air |  |
| 4 | 107.822 | 24.867 | 1.77279 / 49.44 | element 2 |
| 5 | -284.393 | 18.563 | air |  |
| 6 | -64.613 | 12.959 | 1.74 / 28.27 | element 3 |
| 7 | 214.835 | 2.452 | air |  |
| 8 | -388.488 | 12.259 | 1.79668 / 45.42 | element 4 |
| 9 | -69.28 | 1.401 | air |  |
| 10 | -527.755 | 11.208 | 1.713 / 53.97 | element 5 |
| 11 | -138.115 | 134.608 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 3 in text.md |
| bf | paraxial focus from the last surface |  | 134.608 | mm | 0.1 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens is made for water in front of surface 1. The patent uses the index 1.33306 (ν = 53.98).
  Surface 1 here is an extra plane between air and water, without any thickness of water. It changes
  nothing for an object at infinity.
- The text prints r7 = -338.488 mm. It is -388.488 mm: with this one digit the focal length (100.0)
  and the back focus (134.608) both follow to 0.0004 mm. As printed they are 103.5 and 139.9 mm.
- Not in the table above: at the printed magnification of 1/30 the space behind element 1 is 121.847
  mm and the back focus 138.843 mm. A paraxial trace in water gives 138.848 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
