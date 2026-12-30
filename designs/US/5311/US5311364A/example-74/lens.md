# Scanner reading lens, 6 elements, 43 mm, f/3

- lens: US5311364A/example-74
- source: US5311364A
- example: Example 74, table in text.md
- type: reproduction lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 43
- f_number: 3
- half_field_deg: 20
- magnification: -0.1102
- wavelength_um: 0.5876
- reading: AI

## Description

A lens by Ricoh for flatbed scanners, fax machines and digital copiers. It makes a picture of a line
of the original, about nine times smaller, on a row of tiny sensor pixels of 7 µm. The form is a
Topogon, two strongly bent thin lenses around the stop, with a cemented pair on each side against
color errors. Two of the ten surfaces are aspheric. The patent has 90 examples of the same form with
different aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 409.559 from surface 1.
- Stop: 5.2445 behind surface 5, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.151 | 5.762 | 1.72916 / 54.68 | element 1 |
| 2 | 119.161 | 1.763 | 1.78472 / 25.71 | element 2 |
| 3 | 44.562 | 0.1 | air |  |
| 4 | 13.176 | 3.196 | 1.84666 / 23.89 | element 3 |
| 5 | 9.449 | 10.489 | air |  |
| 6 | -10.848 | 3.561 | 1.74077 / 27.79 | element 4 |
| 7 | -16.559 | 0.1 | air | asphere |
| 8 | -146.457 | 1 | 1.68893 / 31.08 | element 5 |
| 9 | 81.221 | 5.971 | 1.72916 / 54.68 | element 6 |
| 10 | -19.532 | 28.367 | air | asphere |
| 11 | infinity | 0.7 | 1.51633 / 64.15 | cover glass of the sensor |
| 12 | infinity | 1.095121 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -0.058301 | 1.29324E-05 | -4.07523E-08 | 6.08806E-10 | -7.34871E-12 |
| 10 | 0.003711 | -3.4588E-07 | -1.72019E-09 | 1.20527E-10 | 1.02839E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 43 | mm | 0.172 | printed | Example 74 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is calculated from the printed magnification, 0.1102 (reduced, upside down).
  The distance of the image behind the cover glass is not printed.
- The text puts the aperture stop between the third and the fourth lens, that is between surfaces 5
  and 6, without a number. The middle of the space is used.
- A10 of surface 7 is printed as 7.34871e-12; -7.34871e-12 is used. With the printed sign the light
  is several times more blurred, and examples 73 and 75 are sharp to the edge of the picture as
  printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
