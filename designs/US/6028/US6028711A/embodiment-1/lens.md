# Scanner lens, 3 elements, 29.35 mm, f/6

- lens: US6028711A/embodiment-1
- source: US6028711A
- example: Tables 2 and 3 in text.md
- type: scanner lens
- elements: 3
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 29.35
- f_number: 6
- half_field_deg: 10.8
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

- Object at a distance of 60.678 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object, with the diffractive surface included.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.135 | 4 | 1.56833 / 62.9 | element 1 |
| 2 | 9.813 | 0.15 | air |  |
| 3 | 8.469 | 3 | 1.492 / 58 | element 2 |
| 4 | 7.502 | 0.16 | air | asphere, diffractive |
| 5 | infinity | 4.43 | air | stop |
| 6 | -7.278 | 8 | 1.492 / 58 | element 3, asphere |
| 7 | -8.431 | 33.0975 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | 7.35696E-04 | 2.12616E-05 | 0 |
| 6 | 0 | -7.00084E-04 | -4.32344E-05 | 0 |
| 7 | 0 | -6.07782E-05 | -1.1705E-06 | -1.2904E-08 |

| surface | C2 | C4 |
|---|---|---|
| 4 | -0.00314072 | -1.41024E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 29.35 | mm | 0.117 | printed | Tables 2 and 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A4 of surface 6 is printed as 7.00084E-04. It is taken with the other sign: the second, fifth and
  sixth embodiments print minus there, and the rays from the axis then miss the image point by 0.008
  mm at most instead of 0.26 mm.
- The patent prints the magnification, not the distances. Object and image distance here are the
  ones that give it, without the two cover glasses.
- A cover glass of 5.00 mm lies in front of the lens (on the page) and one of 0.70 mm on the sensor.
  Their places and glass are not printed, so they are left out.
- The patent corrects the lens for 540 nm; its indices are for the d line. The traced focal length
  at the d line is 0.1 to 0.2 % shorter than printed for this reason.
- The table was read by an AI from the text of the patent and traced before it was taken.
