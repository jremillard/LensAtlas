# Wide-angle projection lens, 12 lenses, f = 13.4 mm, F/2.4, with two thin plastic aspheres on glass

- lens: US6912095B2/example
- source: US6912095B2
- example: exemplary projection lens system, in text.md
- type: projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- f_number: 2.4
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a projection television with a small light modulator, by TAMRON. It throws a picture over
an angle of up to 75 degrees. Two of the lenses carry a thin plastic layer with an aspheric surface.
Two spaces change to focus on screens of 40, 52 and 61 inches. The table runs from the screen to the
light modulator.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | object distance | d8 | d10 |
|---|---|---|---|---|
| 1 | 13.44 | 655.137 | 18.429 | 6.199 |
| 2 | 13.46 | 860.338 | 18.347 | 6.281 |
| 3 | 13.47 | 1014.24 | 18.307 | 6.321 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.5211 | 5.664 | 1.80400 / 46.6 |  |
| 2 | 47.07 | 0.6616 | air |  |
| 3 | 59.1362 | 0.2 | 1.51460 / 50.0 | asphere |
| 4 | 30.4529 | 1.5209 | 1.51742 / 52.4 |  |
| 5 | 16.5258 | 8.1014 | air |  |
| 6 | 187.1679 | 0.2 | 1.51460 / 50.0 | asphere |
| 7 | 1047.1801 | 1.1993 | 1.71300 / 53.8 |  |
| 8 | 14.8704 | d8 | air |  |
| 9 | 39.9719 | 3.2336 | 1.80610 / 40.9 |  |
| 10 | -114.933 | d10 | air |  |
| 11 | 452.0191 | 4.8946 | 1.49700 / 81.6 |  |
| 12 | -57.5905 | 1.6964 | air |  |
| 13 | infinity | 11.3574 | air | aperture stop |
| 14 | 68.0072 | 0.9985 | 1.71300 / 53.8 |  |
| 15 | 32.8066 | 0.9374 | air |  |
| 16 | 107.005 | 6.6125 | 1.49700 / 81.6 |  |
| 17 | -13.4368 | 1.6621 | 1.80610 / 40.9 |  |
| 18 | 57.7852 | 5.8242 | 1.49700 / 81.6 |  |
| 19 | -24.8108 | 0.2775 | air |  |
| 20 | 81.2117 | 5.975 | 1.49700 / 81.6 |  |
| 21 | -34.873 | 0.1977 | air |  |
| 22 | 33.1853 | 5.727 | 1.49700 / 81.6 |  |
| 23 | -375.9139 | 5 | air |  |
| 24 | infinity | 25 | 1.51633 / 64.1 |  |
| 25 | infinity | 2 | air |  |
| 26 | infinity | 3 | 1.48606 / 66.6 |  |
| 27 | infinity | 0.4364162 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 1.1739 | 2.957E-05 | -3.64453E-08 | 9.10168E-11 | 1.01999E-14 |
| 6 | -1105.275 | -1.17552E-05 | 2.15535E-08 | 1.83186E-10 | -3.50046E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length, position 1 | 1 | 13.44 | mm | 0.0538 | printed | table in text.md |
| f_2 | focal length, position 2 | 2 | 13.46 | mm | 0.0538 | printed | table in text.md |
| f_3 | focal length, position 3 | 3 | 13.47 | mm | 0.0539 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text says that the lens can cover "an angle as wide as 75 degrees". This is read as the full
  angle; half of it is used.
- The image distance is not printed. The image comes out 0.436, 0.436 and 0.436 mm behind the last
  glass plate in the three positions.
- The line of surface 10 has a stray "1.80400" behind the distances d10. Surface 10 is followed by
  air: only then do the three focal lengths come out as printed.
- The aspheric formula of the patent has the constant epsilon at the place of K, so K = epsilon.
- The two flat glass blocks at the end are not described in the table. They are probably the prism
  and the cover of the light modulator.
- The table was read by an AI from the text of the patent and traced before it was taken.
