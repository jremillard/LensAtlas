# Camera lens with Fresnel face, 3.68 mm, f/2.8, example 1

- lens: US6717747B2/example-1
- source: US6717747B2
- example: Example 1 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.68
- f_number: 2.8
- half_field_deg: 33.2
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Enplas Corporation from the patent "Image pickup lens". It has 4 elements and 4
aspheric surfaces. The focal length is 3.68 mm at f/2.8, with a half field of 33.2 degrees.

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
- Half field: 33.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.396 | air | stop |
| 2 | 4.024 | 1.662 | 1.62 / 24 | element 1, asphere |
| 3 | 1.677 | 0.02 | 1.492 / 58 | element 2, asphere |
| 4 | 1.677 | 2.052 | 1.543 / 56 | element 3, asphere |
| 5 | -2.391 | 1 | air | Fresnel surface, asphere |
| 6 | infinity | 1 | 1.517 / 64 | element 4 |
| 7 | infinity | 0.8725638 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 0 | -7.697852E-03 | 1.748059E-03 |
| 3 | -0.3406813 | -1.720708E-02 | -6.403819E-03 |
| 4 | -0.3406813 | -1.720708E-02 | -6.403819E-03 |
| 5 | -2.688579 | -1.42359E-02 | 1.669059E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.68 | mm | 0.0147 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K of surface 4 is printed as -0.3406813e+001, that of surface 3 as -0.3406813e+000. The two curves
  lie on each other with a thin layer of adhesive between them and all their other terms are the
  same, so both get -0.3406813.
- Surface 5: Fresnel face. The radius and the aspheric terms describe the curve that gives the
  slopes; the face itself is flat with fine grooves. A tracer that treats it as an ordinary curved
  face gives the same focal length and nearly the same axis.
- The patent prints the Petzval sum 0.344 without its definition; it was not compared.
- The table was read by an AI from the text of the patent and traced before it was taken.
