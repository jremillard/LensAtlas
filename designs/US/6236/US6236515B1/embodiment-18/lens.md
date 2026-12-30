# Zoom lens for compact cameras, 3 elements, 36 to 46 mm, f/5.38 to 6.87

- lens: US6236515B1/embodiment-18
- source: US6236515B1
- example: Embodiment 18, in text.md
- type: zoom lens for compact cameras
- elements: 3
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36 to 46
- f_number: 5.38 to 6.87
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for compact cameras by Minolta Co., Ltd. from the patent "Zoom lens system". It has 3
elements and 4 aspheric surfaces. The focal length is 36 to 46 mm at f/5.38 to 6.87. The table gives
2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r^6 + C8 r^8 in mm at the
  design wavelength of 587.6 nm, first order. At another wavelength λ the path is φ λ / 587.6. A
  negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d7 |
|---|---|---|---|---|
| 1 | 36 | 5.38 | 23.007 | 8.072555 |
| 2 | 46 | 6.87 | 18.021 | 18.80399 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -136.152 | 1.7 | 1.5834 / 30.23 | element 1, asphere |
| 2 | 43.255 | 4 | air | asphere |
| 3 | -71.569 | 3 | 1.493 / 58.34 | element 2 |
| 4 | -9.196 | 1.53 | air | diffractive |
| 5 | infinity | d5 | air | stop |
| 6 | -12.366 | 1 | 1.493 / 58.34 | element 3, asphere |
| 7 | -80.645 | d7 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -4.14596E-04 | 1.87797E-05 | -1.70605E-06 | 9.26432E-08 | -2.66885E-09 | 3.10523E-11 |
| 2 | 0 | -1.43587E-04 | 1.34918E-05 | -6.17394E-07 | 1.68564E-08 | 0 | 0 |
| 6 | 0 | 4.58029E-04 | -6.24285E-06 | 5.18647E-08 | -1.28833E-10 | 5.44119E-13 | -7.18496E-16 |
| 7 | 0 | 3.17412E-04 | -4.79974E-06 | 4.08806E-08 | -1.96731E-10 | 0 | 0 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 4 | -0.0004 | -6.90307E-07 | 1.00244E-06 | -3.57162E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Embodiment 18, in text.md |
| f_2 | focal length | position 2 | 46 | mm | 0.184 | printed | Embodiment 18, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Diffractive surface: the patent prints the phase as (2π/λ)(R2 h² + R4 h⁴ + ...), λ = 585.75 nm.
  The printed focal lengths follow with these numbers, so they are optical path in mm.
- The patent does not print the image distance or the field.
- **Doubtful values:** the third position (f 73.0, F/10.91, d5 11.000) is left out. The printed
  spaces give 75.5 there; 73.0 needs d5 = 11.37.
- The table was read by an AI from the text of the patent and traced before it was taken.
