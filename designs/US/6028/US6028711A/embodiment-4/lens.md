# Scanner lens, 3 elements, 28.14 mm, f/6

- lens: US6028711A/embodiment-4
- source: US6028711A
- example: Tables 8 and 9 in text.md
- type: scanner lens
- elements: 3
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 28.14
- f_number: 6
- half_field_deg: 11.6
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

- Object at a distance of 55.219 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object, with the diffractive surface included.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.82 | 5.88 | 1.492 / 58 | element 1, asphere |
| 2 | 7.327 | 1.6 | air | asphere, diffractive |
| 3 | infinity | 1.17 | air | stop |
| 4 | -4.159 | 2.17 | 1.59 / 30 | element 2 |
| 5 | -6.615 | 0.1 | air | asphere |
| 6 | -51.523 | 1.93 | 1.43925 / 94.7 | element 3 |
| 7 | -6.818 | 45.4044 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 1.84027E-04 | 1.51636E-06 | 2.13444E-07 |
| 2 | 0 | 8.09973E-04 | 4.9816E-05 | 0 |
| 5 | 0 | 3.33507E-05 | -1.81402E-06 | 0 |

| surface | C2 | C4 |
|---|---|---|
| 2 | -0.00125159 | -5.876E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.14 | mm | 0.113 | printed | Tables 8 and 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The exponent of A4 of surface 5 is cut off in the text ("10^-"). It is taken as -5, as in the
  third embodiment.
- The patent prints the magnification, not the distances. Object and image distance here are the
  ones that give it, without the two cover glasses.
- A cover glass of 5.00 mm lies in front of the lens (on the page) and one of 0.70 mm on the sensor.
  Their places and glass are not printed, so they are left out.
- The patent corrects the lens for 540 nm; its indices are for the d line. The traced focal length
  at the d line is 0.1 to 0.2 % shorter than printed for this reason.
- The table was read by an AI from the text of the patent and traced before it was taken.
