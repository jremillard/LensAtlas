# Scanner lens, 3 elements, 29.57 mm, f/6

- lens: US6028711A/embodiment-2
- source: US6028711A
- example: Tables 4 and 5 in text.md
- type: scanner lens
- elements: 3
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 29.57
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

- Object at a distance of 59.671 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object, with the diffractive surface included.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.776 | 4 | 1.755 / 52.3 | element 1 |
| 2 | 8.961 | 0.72 | air |  |
| 3 | 10.634 | 2.19 | 1.492 / 58 | element 2 |
| 4 | 10.884 | 0.62 | air | asphere, diffractive |
| 5 | infinity | 4.58 | air | stop |
| 6 | -7.374 | 8 | 1.492 / 58 | element 3, asphere |
| 7 | -8.391 | 33.644 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | 4.45925E-04 | 4.95265E-06 | 0 |
| 6 | 0 | -7.19582E-04 | -4.39823E-05 | 0 |
| 7 | 0 | -4.72383E-05 | -1.22086E-06 | -4.55621E-09 |

| surface | C2 | C4 |
|---|---|---|
| 4 | -0.00330936 | -7.0512E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 29.57 | mm | 0.118 | printed | Tables 4 and 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Radius 2 is printed as 9.961. It is taken as 8.961: only this one digit brings the focal length
  from 26.3 to the printed 29.57 mm and the rays together. The printed powers of the two other
  lenses follow from the table as it is.
- A4 of surface 7 is printed as 4.72383E-05. It is taken with the other sign: all sister embodiments
  print minus there, and the rays from the axis then miss the image point by 0.007 mm at most
  instead of 0.033 mm.
- The patent prints the magnification, not the distances. Object and image distance here are the
  ones that give it, without the two cover glasses.
- A cover glass of 5.00 mm lies in front of the lens (on the page) and one of 0.70 mm on the sensor.
  Their places and glass are not printed, so they are left out.
- The patent corrects the lens for 540 nm; its indices are for the d line. The traced focal length
  at the d line is 0.1 to 0.2 % shorter than printed for this reason.
- The table was read by an AI from the text of the patent and traced before it was taken.
