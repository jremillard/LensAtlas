# Zoom lens for compact cameras, 2 elements, 31 to 58 mm, f/5.37 to 10.04

- lens: US6236515B1/embodiment-3
- source: US6236515B1
- example: Embodiment 3, in text.md
- type: zoom lens for compact cameras
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 31 to 58
- f_number: 5.37 to 10.04
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for compact cameras by Minolta Co., Ltd. from the patent "Zoom lens system". It has 2
elements and 4 aspheric surfaces. The focal length is 31 to 58 mm at f/5.37 to 10.04. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r^6 + C8 r^8 + C10 r^10 +
  C12 r^12 + C14 r^14 in mm at the design wavelength of 587.6 nm, first order. At another wavelength
  λ the path is φ λ / 587.6. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d6 |
|---|---|---|---|---|
| 1 | 31 | 5.37 | 19.4 | 9.08526 |
| 2 | 42 | 7.27 | 13.777 | 22.21876 |
| 3 | 58 | 10.04 | 9.405 | 41.33527 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 4.2 | air |  |
| 2 | infinity | 1.5 | air | stop |
| 3 | -9.793 | 4.786 | 1.51728 / 69.43 | element 1, asphere |
| 4 | -6.435 | d4 | air | diffractive, asphere |
| 5 | 88.588 | 2 | 1.7495 / 35.27 | element 2, asphere |
| 6 | 17.942 | d6 | air | diffractive, to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -9.5806E-04 | 1.85399E-05 | -1.66241E-05 | 2.47977E-06 | -1.20124E-07 | -7.51889E-09 | 6.32184E-10 |
| 4 | 0 | 2.02436E-04 | -3.25545E-05 | 1.48472E-06 | -1.99811E-08 | 0 | 0 | 0 |
| 5 | 0 | -3.27162E-04 | 2.73193E-06 | -1.43226E-08 | 9.13095E-10 | -2.43145E-11 | 2.38663E-13 | -7.9951E-16 |
| 6 | 0 | -4.30316E-04 | 5.23536E-06 | -4.05296E-08 | 1.30782E-10 | 0 | 0 | 0 |

| surface | C2 | C4 | C6 | C8 | C10 | C12 | C14 |
|---|---|---|---|---|---|---|---|
| 4 | -0.0006 | -0.00015854 | 2.83839E-05 | -3.28294E-06 | 2.56001E-07 | -1.10943E-08 | 1.69945E-10 |
| 6 | 0.00130799 | 2.4593E-05 | -1.27089E-06 | 2.96381E-08 | -3.63719E-10 | 2.25526E-12 | -5.57561E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 31 | mm | 0.124 | printed | Embodiment 3, in text.md |
| f_2 | focal length | position 2 | 42 | mm | 0.168 | printed | Embodiment 3, in text.md |
| f_3 | focal length | position 3 | 58 | mm | 0.232 | printed | Embodiment 3, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Diffractive surface: the patent prints the phase as (2π/λ)(R2 h² + R4 h⁴ + ...), λ = 585.75 nm.
  The printed focal lengths follow with these numbers, so they are optical path in mm.
- The patent does not print the image distance or the field.
- **Misprint corrected:** A8 of surface 6 is printed "-0.405296E-0", the last digit of the exponent
  is lost. E-07 follows from embodiments 4 and 6, and the picture is sharp with it.
- The table was read by an AI from the text of the patent and traced before it was taken.
