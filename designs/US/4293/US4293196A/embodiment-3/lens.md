# Projection lens for a television set, 3 thin plastic elements with Fresnel surfaces, 257 mm, f/1.9

- lens: US4293196A/embodiment-3
- source: US4293196A
- example: Table 3 in text.md
- type: projection lens for television
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 256.54
- f_number: 1.9
- half_field_deg: 28.93
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens for television by Fantacia from the patent "Objective lens system with aspheric
Fresnel elements". It has 3 elements and 3 aspheric surfaces. The focal length is 256.54 mm at
f/1.9, with a half field of 28.93 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent gives inches; all lengths are changed to mm here.
- Fresnel surfaces: the radius and the aspheric terms are those of the curve that gives the slopes
  of the steps. The steps themselves lie on a sphere with the base radius in the remarks. A program
  that puts them on a flat plane finds the light of the edge of the lens in the wrong place.

## System

- Object at a distance of 1458.979 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.93 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.49887 | 2.286 | 1.491 / 57.2 | Fresnel surface on a curved base, base radius 169.799, element 1, asphere |
| 2 | 137.05078 | 71.68642 | air |  |
| 3 | infinity | 64.8589 | air | stop |
| 4 | -196.36142 | 2.286 | 1.491 / 57.2 | Fresnel surface on a curved base, base radius -66.873, element 2, asphere |
| 5 | -70.29196 | 21.82114 | air |  |
| 6 | -709.43736 | 2.286 | 1.491 / 57.2 | element 3, asphere |
| 7 | 337.6295 | 204.556 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -5.68271E-08 | -5.07704E-11 | 9.35965E-15 | -1.1486E-18 |
| 4 | 0 | -1.13048E-06 | 7.14417E-11 | 7.82762E-15 | -6.7293E-18 |
| 6 | 0 | 8.95414E-07 | -1.58651E-10 | 1.6526E-14 | -7.32014E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 256.54 | mm | 1.5 | printed | Table 3 in text.md |
| image_distance | distance from the last surface to the picture tube |  | 204.556 | mm | 3.4 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check: with the steps on their curved bases, light from the axis meets within 0.25 mm of the axis
  up to 60 % of the aperture and within 0.6 mm up to the edge at the printed place of the picture
  tube. With the steps on a plane the edge rays miss by 17 mm.
- Light runs from the projection screen to the picture tube in the table, against its real way. The
  screen is curved, with a radius of about 3300 mm.
- The image distance follows from rays close to the axis 1.5 % longer than printed; the printed
  place is the best one for the whole aperture.
- The formula of the aspheres is a picture that is missing in the text. The terms A, B, C and D are
  taken as those of the 4th to the 10th power, and the first number as the curvature.
- The thickness of the first element is printed as 0.900; the text says that all are 0.09 inches
  thick, as in table 2.
- The third element has a true aspheric surface here, no Fresnel surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
