# Scanner lens, 3 elements, 26.95 mm, f/5.4

- lens: US6028711A/embodiment-9
- source: US6028711A
- example: Tables 18 and 19 in text.md
- type: scanner lens
- elements: 3
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 26.95
- f_number: 5.4
- half_field_deg: 23.5
- magnification: -0.124
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for reading documents in a color scanner by Asahi Kogaku Kogyo Kabushiki Kaisha: one glass
lens and two plastic lenses, with fine diffractive steps on a plastic face that take away the color
error. It images the page 0.124 times as large on the line sensor, at f/5.4.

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

- Object at a distance of 244.509 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object, with the diffractive surface included.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.409 | 4 | 1.492 / 58 | element 1 |
| 2 | 6.136 | 1.06 | air | asphere, diffractive |
| 3 | -14.47 | 1 | 1.59 / 30 | element 2, asphere |
| 4 | -727.215 | 0.2 | air |  |
| 5 | infinity | 0.41 | air | stop |
| 6 | 31.272 | 1.2 | 1.83481 / 42.7 | element 3 |
| 7 | -21.35 | 24.847 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 4.33274E-04 | 3.07341E-05 | 0 |
| 3 | 0 | 6.43786E-05 | 0 | 0 |

| surface | C2 | C4 |
|---|---|---|
| 2 | -0.00163823 | -1.1752E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26.95 | mm | 0.155 | printed | Tables 18 and 19 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The traced focal length is 0.5 % longer than printed. The printed ratios of the lens powers fit
  the table as it is.
- The patent prints the magnification, not the distances. Object and image distance here are the
  ones that give it, without the two cover glasses.
- A cover glass of 1.50 mm lies in front of the lens (on the page) and one of 0.70 mm on the sensor.
  Their places and glass are not printed, so they are left out.
- The patent corrects the lens for 540 nm; its indices are for the d line.
- The table was read by an AI from the text of the patent and traced before it was taken.
