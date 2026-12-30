# Compact camera lens, 3 elements, stop behind, 100 mm, f/3.5

- lens: US4892398A/embodiment-3
- source: US4892398A
- example: Embodiment 3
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
| 1 | 27.747 | 11.364 | 1.4914 / 57.82 | element 1, plastic, asphere |
| 2 | 45.438 | 4.206 | air |  |
| 3 | -60.616 | 3.2 | 1.584 / 31 | element 2, plastic |
| 4 | 34.522 | 1.5 | air |  |
| 5 | 54.4 | 7.386 | 1.805 / 40.97 | element 3, glass |
| 6 | -61.975 | 4.737 | air |  |
| 7 | infinity | 80.678 | air | stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 2.8547E-06 | -1.6114E-08 | 1.3227E-10 | -4.6555E-13 | 4.9329E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | head of Table 3 |
| f_12 | focal length of surfaces 1 to 4 |  | -73.2 | mm | 0.1 | printed | Table 3, |f12|/f |
| f_3 | focal length of element 3 |  | 37 | mm | 0.1 | printed | Table 3, f3/f |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints A = 0 as the first coefficient and B to F for the next powers. A is taken as the
  term of y² , which is 0, and B to F as those of y⁴ to y¹². The equation is a picture in the text.
- **Doubtful values:** with the coefficients as printed, the light on the axis at f/3.5 is spread
  five times as far as in the other three embodiments (0.23 mm against 0.05, for f = 100 mm). With
  all five signs turned around it would be 0.03 mm, but the picture away from the axis would not get
  better. So the signs are kept as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
