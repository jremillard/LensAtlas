# Compact camera lens, 3 elements, stop behind, 100 mm, f/3.5

- lens: US4892398A/embodiment-4
- source: US4892398A
- example: Embodiment 4
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle triplet for pocket cameras with the stop behind the last lens, where shutter and
diaphragm can be simple. The first two lenses are plastic and the third is dense glass. The front
face is aspheric. All lengths are for a focal length of 100 mm and can be scaled. From the patent
"Triplet type objective with a diaphragm arranged behind the lens system".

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
- Half field: 30 degrees.
- Image plane: the last thickness is the paraxial image distance, because no distance is printed.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.764 | 11.403 | 1.4914 / 57.82 | element 1, plastic, asphere |
| 2 | 46.42 | 4.191 | air |  |
| 3 | -46.621 | 3.4 | 1.584 / 31 | element 2, plastic |
| 4 | 36.165 | 1.3 | air |  |
| 5 | 54.768 | 6.77 | 1.811 / 44.88 | element 3, glass |
| 6 | -51.016 | 4.737 | air |  |
| 7 | infinity | 84.058 | air | stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -4.0165E-07 | 3.3894E-09 | -3.8542E-11 | 1.4267E-13 | -1.7391E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | head of Table 4 |
| f_12 | focal length of surfaces 1 to 4 |  | -58.7 | mm | 0.1 | printed | Table 4, |f12|/f |
| f_3 | focal length of element 3 |  | 33.5 | mm | 0.1 | printed | Table 4, f3/f |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints A = 0 as the first coefficient and B to F for the next powers. A is taken as the
  term of y² , which is 0, and B to F as those of y⁴ to y¹². The equation is a picture in the text.
- The table was read by an AI from the text of the patent and traced before it was taken.
