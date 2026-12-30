# Zoom lens for compact cameras, 2 elements, 31 to 48.5 mm, f/5.9 to 9.23

- lens: US6236515B1/embodiment-2
- source: US6236515B1
- example: Embodiment 2, in text.md
- type: zoom lens for compact cameras
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 31 to 48.5
- f_number: 5.9 to 9.23
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for compact cameras by Minolta Co., Ltd. from the patent "Zoom lens system". It has 2
elements and 4 aspheric surfaces. The focal length is 31 to 48.5 mm at f/5.9 to 9.23. The table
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
| 1 | 31 | 5.9 | 19.513 | 9.355632 |
| 2 | 36.7 | 6.99 | 13.912 | 18.80976 |
| 3 | 48.5 | 9.23 | 6.5 | 38.3827 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2.8 | air |  |
| 2 | infinity | 1.5 | air | stop |
| 3 | -10.834 | 4.5 | 1.51728 / 69.43 | element 1, asphere |
| 4 | -6.979 | d4 | air | diffractive, asphere |
| 5 | 65.929 | 3.58 | 1.744 / 44.93 | element 2, asphere |
| 6 | 21.449 | d6 | air | diffractive, to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -7.98322E-04 | -2.51344E-05 | 1.45871E-06 | -3.54094E-07 | -1.7657E-08 | 7.97744E-09 | -5.22065E-10 |
| 4 | 0 | -1.30032E-05 | -1.90665E-05 | 8.57751E-07 | -2.17195E-08 | 0 | 0 | 0 |
| 5 | 0 | -1.0127E-04 | -1.66409E-06 | 3.06812E-08 | 3.37143E-10 | -1.26677E-11 | 1.15143E-13 | -3.52772E-16 |
| 6 | 0 | -1.77819E-04 | 8.82777E-07 | -1.92044E-09 | -1.54742E-12 | 0 | 0 | 0 |

| surface | C2 | C4 | C6 | C8 | C10 | C12 | C14 |
|---|---|---|---|---|---|---|---|
| 4 | -0.00072377 | -8.83523E-05 | 2.54016E-05 | -5.05225E-06 | 6.03699E-07 | -3.78775E-08 | 9.47243E-10 |
| 6 | 0.000318064 | 3.30954E-05 | -1.60631E-06 | 3.52324E-08 | -3.84339E-10 | 2.03238E-12 | -4.15012E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 31 | mm | 0.124 | printed | Embodiment 2, in text.md |
| f_2 | focal length | position 2 | 36.7 | mm | 0.147 | printed | Embodiment 2, in text.md |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | Embodiment 2, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A16 of surface 3 is printed here as -6.22065E-10. The sister patent US6067196A prints
  -5.22065E-10, which brings the light on the axis together four times better; it is used here.
- Diffractive surface: the patent prints the phase as (2π/λ)(R2 h² + R4 h⁴ + ...), λ = 585.75 nm.
  The printed focal lengths follow with these numbers, so they are optical path in mm.
- The patent does not print the image distance or the field.
- **Misprint corrected:** A12 of surface 3 is printed "-1.76570E-0", the last digit of the exponent
  is lost. E-08 is the only power of ten that keeps the picture sharp, and the same term of
  embodiments 1 and 4 has E-08.
- The table was read by an AI from the text of the patent and traced before it was taken.
