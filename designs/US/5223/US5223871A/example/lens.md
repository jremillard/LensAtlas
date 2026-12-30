# Wide-angle lens of a disposable camera, 2 elements, 17 mm, f/11

- lens: US5223871A/example
- source: US5223871A
- example: Example of the lens
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 11
- wavelength_um: 0.5876
- reading: AI

## Description

A very simple wide-angle lens for a camera that is sold with the film inside: a negative meniscus in
front, a positive one behind it, and the stop at the back. From the patent "Camera unit".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter 1.545.
- Half field: 52.5 degrees.
- Image plane: the last thickness is the paraxial image distance, because no distance is printed.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.27 | 1 | 1.61117 / 55.9 | element 1, SK8, asphere |
| 2 | 7.02 | 5 | air | asphere |
| 3 | 5.06 | 2.5 | 1.62299 / 58.1 | element 2, SK15, asphere |
| 4 | 17.07 | 1.5 | air |  |
| 5 | infinity | 17.925 | air | stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | -0.115 | -4.5E-05 | 3.01E-08 |
| 2 | -0.825 | 3.91E-05 | -2.98E-08 |
| 3 | -0.9086 | 2.51E-05 | -3E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length of element 1 |  | -17.201 | mm | 0.0688 | printed | text after the aspheric coefficients |
| f_2 | focal length of element 2 |  | 10.69 | mm | 0.0428 | printed | text after the aspheric coefficients |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The entrance pupil is 17 mm divided by the printed F-number of 11.
- The focal length of the table is 17.32 mm. The patent says 17 mm in round numbers, so it is not
  compared. The focal lengths of both lenses fit to all digits.
- f1 is printed without its minus sign. The printed ratio f1/f2 = -1.609 has it.
- The table prints no Abbe numbers. The text names the glasses SK8 and SK15; their catalog values
  55.9 and 58.1 are used here. In another place the text says that the lens is made of PMMA, which
  does not fit the indexes.
- The stop is taken at d4 = 1.5 behind the last surface: the drawing has a diaphragm there.
- The printed k (0.885, 0.175 and 0.0914) is 1 + K of the usual form: so the light of the axis meets in
  0.005 mm, with k taken as K only in 0.05 mm. US5508848A prints the same lens as embodiment 3.
- The coefficient k of surface 1 is printed as "1=8.85 x 10^-1". Letter k is meant, as in the lists
  of the other surfaces.
- Half field: the text describes a camera with "the above lens": angle of view 105 degrees, picture
  36 x 24 mm. Its fixed F-number there is 13.5; the F-number 11 of the lens data is used here.
- The table was read by an AI from the text of the patent and traced before it was taken.
