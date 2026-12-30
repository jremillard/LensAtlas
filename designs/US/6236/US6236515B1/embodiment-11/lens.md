# Zoom lens for compact cameras, 4 elements, 36 to 68 mm, f/5.29 to 10

- lens: US6236515B1/embodiment-11
- source: US6236515B1
- example: Embodiment 11, in text.md
- type: zoom lens for compact cameras
- elements: 4
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 5.29 to 10
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for compact cameras by Minolta Co., Ltd. from the patent "Zoom lens system". It has 4
elements and 2 aspheric surfaces. The focal length is 36 to 68 mm at f/5.29 to 10. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r^6 + C8 r^8 + C10 r^10 +
  C12 r^12 in mm at the design wavelength of 587.6 nm, first order. At another wavelength λ the path
  is φ λ / 587.6. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d9 |
|---|---|---|---|---|
| 1 | 36 | 5.29 | 11.855 | 12.23121 |
| 2 | 46 | 6.77 | 7.857 | 23.06651 |
| 3 | 68 | 10 | 3.2 | 46.90903 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.576 | 1.8 | 1.58913 / 61.11 | element 1, diffractive, asphere |
| 2 | 14.97 | 6.457 | air |  |
| 3 | 46.57 | 2.8 | 1.48749 / 70.44 | element 2 |
| 4 | -11.85 | 1.6 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | -30.608 | 2.5 | 1.5834 / 30.23 | element 3, asphere |
| 7 | -14.439 | 2.666 | air |  |
| 8 | -8.978 | 1 | 1.66755 / 41.98 | element 4 |
| 9 | -54.603 | d9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 13.478606 | -1.87833E-04 | -2.30469E-06 | -2.54578E-08 | -1.39817E-10 | 0 |
| 6 | 4.9478 | 9.8621E-05 | -5.4551E-07 | 4.9537E-08 | -6.8701E-10 | 4.975E-12 |

| surface | C2 | C4 | C6 | C8 | C10 | C12 |
|---|---|---|---|---|---|---|
| 1 | -0.0009 | 2.00481E-05 | -4.7791E-07 | 2.20685E-09 | -2.51251E-10 | 6.00675E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Embodiment 11, in text.md |
| f_2 | focal length | position 2 | 46 | mm | 0.184 | printed | Embodiment 11, in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | Embodiment 11, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Diffractive surface: the patent prints the phase as (2π/λ)(R2 h² + R4 h⁴ + ...), λ = 585.75 nm.
  The printed focal lengths follow with these numbers, so they are optical path in mm.
- The patent does not print the image distance or the field.
- **Misprint corrected:** the radius of surface 7 is printed 14.439. With -14.439 all three focal
  lengths are right.
- **Misprint corrected:** the index of the second lens is printed 1.48794. The Abbe number 70.44
  belongs to 1.48749, as in the other embodiments.
- The exponents of A4 to A10 of surface 1 are printed without the letter E ("-0.187833-03").
- The table was read by an AI from the text of the patent and traced before it was taken.
