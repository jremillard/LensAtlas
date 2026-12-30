# Camera lens of three plastic elements, 154 mm, f/8

- lens: US6215959B1/embodiment-3
- source: US6215959B1
- example: Third Embodiment in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 153.92
- f_number: 8
- wavelength_um: 0.5876
- reading: AI

## Description

The taking lens of a camera by Olympus with three plastic elements and two aspheric faces. The
patent is about an autofocus that follows the shift of the image with temperature: by its own
numbers this lens moves the image by -1.6 mm at 50 °C and by +1.4 mm at -10 °C.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.884 | 17.9 | 1.49241 / 57.66 | element 1 |
| 2 | 37.536 | 5.2 | air | asphere |
| 3 | -165.582 | 2.9 | 1.58423 / 30.49 | element 2 |
| 4 | 23.742 | 3.2 | air |  |
| 5 | 25.632 | 12.9 | 1.50137 / 56.4 | element 3 |
| 6 | -81.78 | 2.9 | air | asphere |
| 7 | infinity | 115.5459 | air | stop, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0.519 | 3.8181E-06 | -1.7258E-09 | 8.5237E-13 | -1.1266E-15 | -3.3069E-18 |
| 6 | -23.068 | -6.522E-07 | 5.3288E-09 | 1.3385E-13 | 1.2833E-18 | -4.0041E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 153.92 | mm | 0.616 | printed | Third Embodiment in text.md |
| image_distance | distance of the image plane behind the stop, as printed |  | 115.841 | mm | 0.5 | printed | printed d_7, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the image plane 115.841 behind the stop. The paraxial focus is at 115.546; the
  rays from the edge of the aperture meet farther back, so the printed plane is the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
