# Small lens for an image sensor, 2 elements, 1.8 mm, f/4

- lens: US5251069A/example-16
- source: US5251069A
- example: Example 16, in text.md
- type: miniature camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.8
- f_number: 4.0
- half_field_deg: 39.7
- wavelength_um: 0.5876
- reading: AI

## Description

A very small wide-angle lens by Asahi Kogaku (Pentax) for an image sensor: a negative front lens and
a thick positive lens, with a cover glass behind them. The light meets the image almost at a right
angle. 2 elements, 3 aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.168 | 1 | 1.54510 / 54.3 | element 1, asphere |
| 2 | 2.028 | 4.087 | air | asphere |
| 3 | 1.987 | 4.488 | 1.54510 / 54.3 | element 2, asphere |
| 4 | -4.271 | 0.5 | air |  |
| 5 | infinity | 0.7 | 1.51633 / 64.1 | cover glass |
| 6 | infinity | 2.0688 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0.0324 | 1.3425E-02 | -5.70018E-04 | 1.95283E-05 |
| 2 | 0.1532 | -2.65704E-02 | 7.0037E-03 | -9.184E-04 |
| 3 | -0.8823 | -1.21141E-03 | 1.96613E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8 | mm | 0.0072 | printed | Table 16 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints a stop 0.656 mm behind surface 4, but the cover glass begins at 0.500 mm. The
  text says that the stop is inside the lens. Surface 4 stands for it here.
- The patent gives the third set of aspheric terms to surface 4. It belongs to surface 3: only then
  the lens is sharp (0.017 instead of 0.053 mm at the edge of the aperture), and the image height
  for 39.7 degrees is 1.49 mm as for a lens without much distortion. Examples 15, 17 and 18 have the
  third set on surface 3 too.
- The table was read by an AI from the text of the patent and traced before it was taken.
