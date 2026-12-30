# Scanner lens, 3 elements, 28.56 mm, f/6

- lens: US6028711A/embodiment-3
- source: US6028711A
- example: Tables 6 and 7 in text.md
- type: scanner lens
- elements: 3
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 28.56
- f_number: 6
- half_field_deg: 11.8
- magnification: -0.7559
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for reading documents in a color scanner by Asahi Kogaku Kogyo Kabushiki Kaisha: one glass
lens and two plastic lenses, with fine diffractive steps on a plastic face that take away the color
error. It images the page 0.7559 times as large on the line sensor, at f/6.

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

- Object at a distance of 55.188 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object, with the diffractive surface included.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.399 | 6.26 | 1.492 / 58 | element 1, asphere |
| 2 | 6.555 | 0.8 | air | asphere, diffractive |
| 3 | infinity | 2.78 | air | stop |
| 4 | -4.089 | 1.95 | 1.492 / 58 | element 2 |
| 5 | -6.358 | 0.2 | air | asphere |
| 6 | -38.749 | 2.49 | 1.43925 / 94.7 | element 3 |
| 7 | -6.818 | 43.6754 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 1.19082E-04 | 4.40075E-07 | 1.24629E-07 |
| 2 | 0 | 7.96646E-04 | 3.02702E-05 | 0 |
| 5 | 0 | 4.74519E-05 | 1.12794E-06 | 0 |

| surface | C2 | C4 |
|---|---|---|
| 2 | -0.00224698 | -1.35148E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.56 | mm | 0.114 | printed | Tables 6 and 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A4 of surface 5 is printed as -4.74519E-05. It is taken with the other sign: the fourth embodiment
  prints plus there, and the rays from the axis then miss the image point by 0.013 mm at most
  instead of 0.10 mm.
- The patent prints the magnification, not the distances. Object and image distance here are the
  ones that give it, without the two cover glasses.
- A cover glass of 5.00 mm lies in front of the lens (on the page) and one of 0.70 mm on the sensor.
  Their places and glass are not printed, so they are left out.
- The patent corrects the lens for 540 nm; its indices are for the d line. The traced focal length
  at the d line is 0.1 to 0.2 % shorter than printed for this reason.
- The table was read by an AI from the text of the patent and traced before it was taken.
