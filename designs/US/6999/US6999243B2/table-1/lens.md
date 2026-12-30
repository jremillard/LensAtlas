# Heat camera zoom lens with two diffractive surfaces, 50 mm setting, f/1

- lens: US6999243B2/table-1
- source: US6999243B2
- example: Table 1 (listing) and Table 2 in text.md
- type: infrared lens
- elements: 3
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 50
- f_number: 1
- wavelength_um: 10.238
- reading: AI

## Description

A lens for a heat camera by Raytheon that switches between 25 and 50 mm when its middle lens moves.
The materials are chosen so that the focus does not move when the temperature changes. Fine grooves
on two faces correct the colors. The setting for 50 mm is listed.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The patent names only the materials. The indices are the usual ones near 10 um: 2.6035 for the
  glass 1173 (Ge28Sb12Se60), 4.0032 for germanium and 3.4179 for silicon.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² in mm at the design wavelength of
  10.2 um, first order. At another wavelength λ the path is φ λ / 10.2 (λ in um). A negative C2
  focuses.

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 5.08.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.77768 | 8.128 | 2.6035 | lens 1, glass TI 1173 |
| 2 | 37.101018 | 36.7284 | air | diffractive, asphere, stop |
| 3 | -142.99692 | 2.54 | 4.0032 | lens 2, germanium |
| 4 | 280.334466 | 7.4676 | air | asphere |
| 5 | 34.336482 | 7.62 | 2.6035 | lens 3, glass TI 1173, asphere |
| 6 | infinity | 24.2062 | air | diffractive |
| 7 | infinity | 0.635 | 3.4179 | window of the sensor, silicon, plane parallel |
| 8 | infinity | 0.762 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 4.619375380483E-07 | 5.386161702106E-10 | -7.622260743316E-14 | 3.756151754094E-16 |
| 4 | 0 | 1.017827232505E-06 | 9.894745287603E-10 | 7.55311940524E-14 | 6.802227436677E-15 |
| 5 | 0 | -4.677341834999E-06 | -1.041610879038E-09 | -2.398644380519E-12 | 1.658762881926E-15 |

| surface | C2 |
|---|---|
| 2 | -1.917008E-04 |
| 6 | -5.568110E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50 | mm | 0.3 | printed | text: 25 to 50 mm zoom, text.md |
| image_distance | paraxial distance of the image from surface 8 |  | 0.762 | mm | 0.2 | printed | thickness of surface 10 in the listing, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives inches; all numbers here were multiplied by 25.4 (aspheric terms accordingly).
- The listing has the glass of the first lens and the space behind it in a strange order. The second
  table is clear: 0.32 inch of glass, then 1.446 inch of air, which is 0.32 + 1.126 in the listing.
- For the setting of 25 mm the patent prints no spaces. By calculation the middle lens moves
  forward: with d2 = 14.73 mm and d4 = 29.46 mm the focal length is 25.1 mm and the image stays in
  place.
- How the table was proven: the focal length is 49.98 mm, the image is in place, and all rays of the
  full aperture f/1 meet within 34 µm of the axis, less than one sensor element of 50 µm. With other
  signs of the grooves or of the aspheric terms they do not.
- The table was read by an AI from the text of the patent and traced before it was taken.
