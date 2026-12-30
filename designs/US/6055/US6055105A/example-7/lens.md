# Camera lens with a diffractive surface, 3.8 mm, f/2.8, example 7

- lens: US6055105A/example-7
- source: US6055105A
- example: Example 7 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.8
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A lens of two elements for a small video camera by Matsushita, a negative one in front and a
positive one behind it. Fine grooves on the back face of the second lens correct the colors, which
one kind of glass cannot do alone.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ in mm at the design
  wavelength of 0.5876 um, first order. At another wavelength λ the path is φ λ / 0.5876 (λ in um).
  A negative C2 focuses.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25 | 1.2 | 1.52538 / 56.66 | asphere |
| 2 | 2.762 | 3.7 | air |  |
| 3 | 2.499966 | 3.5 | 1.52538 / 56.66 | asphere |
| 4 | -10.7377 | 1 | air | diffractive, asphere |
| 5 | infinity | 1.8 | 1.51633 / 64.1 | filter or face plate, plane parallel |
| 6 | infinity | 2.401 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 1.14602E-03 | 5.02799E-05 | -9.66224E-06 |
| 3 | 0.52478 | -4.23767E-03 | -2.5171E-03 | 0 |
| 4 | 0 | 1.9868E-02 | 9.63528E-04 | 2.10456E-03 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 4 | -1.42690E-02 | 2.25759E-03 | -2.36282E-03 | -5.09034E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.8 | mm | 0.046 | printed | F in the table, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the radius of surface 3 is printed as 24.49966 and taken as 2.499966. As
  printed the focal length would be 65 mm. With 2.449966 it is 3.72 mm and the edge rays miss the
  focus by 33 µm; with 2.499966 it is 3.80 mm, the printed value, and they miss it by 4 µm. The K of
  surface 5 is printed as 0.0198680, which is the term D of the same column; 0 is taken, as for
  surface 4.
- The patent describes the grooves as a layer without thickness with the index 5877 between two
  nearly equal faces (the "high refraction index method"). Here they are an ordinary diffractive
  surface on the second of these faces. Its terms are (5877 - 1) times the difference of the two
  faces, as a series in r.
- The radii are printed with five decimals. The power of the grooves is a small difference of two
  radii times 5877, so the rounding alone changes the focal length by up to 1 percent. The table
  gives 3.80 mm, the patent prints 3.8 mm.
- The patent does not print the distance of the image; the last thickness is the paraxial focus.
- How the table was proven: the focal length, and the rays of the full aperture, which meet within 4
  µm of the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
