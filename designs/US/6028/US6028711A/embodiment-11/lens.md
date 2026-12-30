# Scanner lens, 3 elements, 26.94 mm, f/7

- lens: US6028711A/embodiment-11
- source: US6028711A
- example: Tables 22 and 23 in text.md
- type: scanner lens
- elements: 3
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 26.94
- f_number: 7
- half_field_deg: 23.6
- magnification: -0.124
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for reading documents in a color scanner by Asahi Kogaku Kogyo Kabushiki Kaisha: one glass
lens and two plastic lenses, with fine diffractive steps on a plastic face that take away the color
error. It images the page 0.124 times as large on the line sensor, at f/7.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ in mm at the d line (587.6 nm),
  first order, so in radians 2π φ / 0.0005876. At another wavelength λ the path is φ λ / 587.6 nm. A
  negative C2 focuses. The patent prints P2 and P4 in waves: C2 = 0.0005876 P2.

## System

- Object at a distance of 243.787 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object, with the diffractive surface included.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.8 | 4.5 | 1.492 / 58 | element 1 |
| 2 | 6.459 | 0.87 | air | asphere, diffractive |
| 3 | infinity | 0.49 | air | stop |
| 4 | -15.898 | 1 | 1.59 / 30 | element 2, asphere |
| 5 | -279.184 | 0.6 | air |  |
| 6 | 40.623 | 1.35 | 1.883 / 40.8 | element 3 |
| 7 | -22 | 24.183 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 4.50107E-04 | 3.48831E-05 | 0 |
| 4 | 0 | 8.11168E-05 | -8.44515E-06 | 0 |

| surface | C2 | C4 |
|---|---|---|
| 2 | -0.00193027 | -1.1752E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26.94 | mm | 0.116 | printed | Tables 22 and 23 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The traced focal length is 0.4 % longer than printed. The printed ratios of the lens powers fit
  the table as it is.
- A4 of surface 4 is printed as -8.11168E-05. It is taken with the other sign: the ninth embodiment,
  which is built alike, prints plus there, and the rays from the axis then miss the image point by
  0.003 mm at most instead of 0.035 mm.
- The patent prints the magnification, not the distances. Object and image distance here are the
  ones that give it, without the two cover glasses.
- A cover glass of 1.50 mm lies in front of the lens (on the page) and one of 0.70 mm on the sensor.
  Their places and glass are not printed, so they are left out.
- The patent corrects the lens for 540 nm; its indices are for the d line.
- The table was read by an AI from the text of the patent and traced before it was taken.
