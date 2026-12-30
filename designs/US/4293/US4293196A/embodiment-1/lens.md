# Projection lens for a television set, 3 thin plastic elements with Fresnel surfaces, 338 mm, f/1.56

- lens: US4293196A/embodiment-1
- source: US4293196A
- example: Table 1 in text.md
- type: projection lens for television
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 337.82
- f_number: 1.56
- half_field_deg: 22.4
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens for television by Fantacia from the patent "Objective lens system with aspheric
Fresnel elements". It has 3 elements and 3 aspheric surfaces. The focal length is 337.82 mm at
f/1.56, with a half field of 22.4 degrees.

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

- Object at a distance of 1868.089 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 148.65459 | 2.286 | 1.491 / 57.2 | Fresnel surface on a curved base, base radius 418.44, element 1, asphere |
| 2 | 345.4146 | 124.70638 | air |  |
| 3 | infinity | 117.9068 | air | stop |
| 4 | -352.43391 | 2.286 | 1.491 / 57.2 | Fresnel surface on a curved base, base radius -96.114, element 2, asphere |
| 5 | -105.14838 | 29.92882 | air |  |
| 6 | -591.32062 | 2.286 | 1.491 / 57.2 | Fresnel surface on a curved base, base radius 885.088, element 3, asphere |
| 7 | 660.4 | 208.29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.22975E-08 | -2.10364E-12 | 9.54671E-17 | -6.13815E-21 |
| 4 | 0 | -4.2841E-07 | 2.05795E-11 | -8.56323E-16 | -1.40819E-19 |
| 6 | 0 | 3.58809E-07 | -2.8901E-11 | 1.38829E-15 | -2.82519E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 337.82 | mm | 1.5 | printed | Table 1 in text.md |
| image_distance | distance from the last surface to the picture tube |  | 208.29 | mm | 3.4 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check: with the steps on their curved bases, light from the axis meets within 0.15 mm of the axis
  up to 60 % of the aperture and 0.5 mm up to 80 %; the edge rays miss by 2 mm at the printed place
  of the picture tube. With the steps on a plane the edge rays miss by 3 mm.
- Light runs from the projection screen to the picture tube in the table, against its real way. The
  screen is curved, with a radius of about 3300 mm.
- The image distance follows from rays close to the axis 0.5 % longer than printed; the printed
  place is the best one for the whole aperture.
- The formula of the aspheres is a picture that is missing in the text. The terms A, B, C and D are
  taken as those of the 4th to the 10th power, and the first number as the curvature.
- The table was read by an AI from the text of the patent and traced before it was taken.
