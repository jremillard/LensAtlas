# Zoom lens with a diffractive surface, f = 3.34 to 9.65 mm

- lens: US6101044A/embodiment-4
- source: US6101044A
- example: Embodiment 4
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.34 to 9.65
- f_number: 2.54 to 4.1
- half_field_deg: 10.55 to 28.3
- wavelength_um: 0.5876
- reading: AI

## Description

A short zoom lens by Minolta with few lenses. One surface carries fine rings that bend the light by
diffraction and so correct the colors, a job that needs extra glass otherwise.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + … in mm at the design
  wavelength of 0.5876 um, first order, so in radians 2π φ / 0.0005876. At another wavelength λ the
  path is φ λ / 0.5876. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 |
|---|---|---|---|---|---|
| 1 | 3.34 | 2.54 | 28.3 | 6.941 | 4.911 |
| 2 | 5.68 | 3.1 | 17.6 | 2.937 | 7.165 |
| 3 | 9.65 | 4.1 | 10.55 | 0.586 | 10.986 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100 | 0.8 | 1.75450 / 51.57 | asphere |
| 2 | 4.716 | 0.926 | air | asphere |
| 3 | 5.006 | 3 | 1.84666 / 23.82 | asphere |
| 4 | 4.443 | d4 | air | asphere, diffractive |
| 5 | infinity | 0.1 | air | aperture stop |
| 6 | 27.182 | 3.38 | 1.49310 / 83.58 | asphere, diffractive |
| 7 | -3.068 | d7 | air | asphere, diffractive |
| 8 | infinity | 3.6 | 1.54426 / 69.60 |  |
| 9 | infinity | 1.2729 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 1.661409E-02 | -9.4613166E-04 | 8.198222E-06 | 0 | 0 |
| 2 | 0 | 1.7239183E-02 | 2.1992477E-03 | 2.2239041E-04 | -1.1064369E-04 | 6.7600109E-06 |
| 3 | 0 | -6.7596727E-03 | 1.8703213E-03 | -1.6763363E-04 | -6.8743446E-06 | 1.8013972E-06 |
| 4 | 0 | -1.2043298E-02 | 2.0686306E-03 | -4.3883134E-04 | 3.0161085E-05 | 0 |
| 6 | 0 | -9.6695261E-03 | -6.0140199E-04 | -3.6310251E-05 | -5.7609604E-05 | 0 |
| 7 | 0 | 1.3621595E-03 | -1.3319191E-04 | 3.3759508E-05 | -3.0091588E-06 | 0 |

| surface | C2 | C4 |
|---|---|---|
| 4 | 4.0780988E-03 | 0 |
| 6 | -3.4366634E-03 | -3.6918886E-04 |
| 7 | -1.049982E-03 | 1.5981976E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.34 | mm | 0.0134 | printed | heading of the table |
| f_2 | focal length | position 2 | 5.68 | mm | 0.0227 | printed | heading of the table |
| f_3 | focal length | position 3 | 9.65 | mm | 0.0386 | printed | heading of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table gives A10 of surface 6 as +0.57609604E-4. With the minus sign the mean spot over field
  and zoom shrinks from 0.072 to 0.013 mm, so the minus sign is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
- **Corrected:** the calculated image distance was 1.731127 here. The narrow beam on the axis meets at 1.2729;
  two separate calculations agree on this.
