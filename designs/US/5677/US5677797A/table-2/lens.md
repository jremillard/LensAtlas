# Magnifier with relay for a head-worn display, 15 mm

- lens: US5677797A/table-2
- source: US5677797A
- example: Table 2, in text.md
- type: eyepiece
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: -15.0
- f_number: 3.0
- half_field_deg: 30.0
- wavelength_um: 0.54607
- reading: AI

## Description

A magnifier for a small display that is worn on the head or built into a helmet, by U.S. Precision
Lens, from the patent "Method for correcting field curvature". The light is traced from the eye to
the display. The eyepiece makes a picture inside the tube, and a second group with many aspheres
makes it smaller on the display. A lens near the middle has the task to make the picture flat.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 20 | air | stop, the pupil of the eye |
| 2 | -18.1187 | 8 | 1.491 / 57 |  |
| 3 | -14.7612 | 64.32226 | air | asphere |
| 4 | 119.263 | 5 | 1.491 / 57 | Fresnel surface |
| 5 | -40.9946 | 114.3322 | air | asphere, Fresnel surface |
| 6 | 15.5581 | 11 | 1.491 / 57 |  |
| 7 | -23.5326 | 1.38349 | air | asphere |
| 8 | -24.6896 | 2 | 1.595 / 30.8 | asphere |
| 9 | -83.0367 | 12.84186 | air |  |
| 10 | 258.1861 | 5 | 1.491 / 57 | asphere |
| 11 | -11.3889 | 8.7229 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 1.1704E-05 | -3.6411E-07 | 1.3398E-10 | 4.1023E-12 | 1.179E-14 | -4.1968E-17 |
| 5 | 0 | 3.0781E-07 | 4.4689E-10 | 2.3489E-12 | 1.7847E-15 | -4.0405E-18 | 1.4447E-21 |
| 7 | -3 | 1.4779E-05 | -2.0056E-07 | -4.8487E-10 | -6.9824E-12 | -1.051E-13 | -8.4476E-16 |
| 8 | 0 | 2.075E-06 | -1.2019E-06 | 4.6685E-09 | 7.2707E-11 | -3.4242E-13 | -1.3501E-14 |
| 10 | 4.9135 | -6.8936E-04 | 3.8754E-07 | 1.5668E-08 | 3.1562E-10 | -3.0903E-12 | -9.3135E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -15 | mm | 0.03 | printed | Table 2 |
| bf | paraxial image from the last surface of the table |  | 8.7229 | mm | 0.18 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 4 and 5 are marked "f" in the patent, Fresnel surfaces, which this file did not say
  before: light meets each at its vertex plane and is bent as if it had the slope of the curve at
  that height. The curve is given by the radius and the aspheric terms.
- The focal length is negative because there is a picture inside the lens.
- The plane surface 1 is the pupil where the eye is. The table starts there.
- Conic constant: the patent prints it as CONST. It is used as the usual K.
- The last distance of the table is the best place for the picture, a little off the paraxial focus.
  So the paraxial image distance is compared only where both are close, with a tolerance for that.
- The table was read by an AI from the text of the patent and traced before it was taken.
