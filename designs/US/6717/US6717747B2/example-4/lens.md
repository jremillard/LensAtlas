# Camera lens with Fresnel face, 3.68 mm, f/2.8, example 4

- lens: US6717747B2/example-4
- source: US6717747B2
- example: Example 4 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.68
- f_number: 2.8
- half_field_deg: 31.8
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Enplas Corporation from the patent "Image pickup lens". It has 4 elements and 4
aspheric surfaces. The focal length is 3.68 mm at f/2.8, with a half field of 31.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.054 | air | stop |
| 2 | 3.906 | 2.853 | 1.62 / 24 | Fresnel surface, element 1, asphere |
| 3 | 1.966 | 0.02 | 1.492 / 58 | element 2, asphere |
| 4 | 1.966 | 1.625 | 1.543 / 56 | element 3, asphere |
| 5 | -2.242 | 1 | air | Fresnel surface, asphere |
| 6 | infinity | 1 | 1.517 / 64 | element 4 |
| 7 | infinity | 0.4842008 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 0 | -2.661284E-03 | 1.640092E-03 |
| 3 | -4.783934 | 4.119274E-02 | -4.120893E-03 |
| 4 | -4.783934 | 4.119274E-02 | -4.120893E-03 |
| 5 | -2.625853 | -1.153677E-02 | 1.25931E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.68 | mm | 0.0147 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 2 and 5: Fresnel face. The radius and the aspheric terms describe the curve that gives
  the slopes; the face itself is flat with fine grooves. A tracer that treats it as an ordinary
  curved face gives the same focal length and nearly the same axis.
- The patent prints the Petzval sum -0.074 without its definition; it was not compared.
- The table was read by an AI from the text of the patent and traced before it was taken.
