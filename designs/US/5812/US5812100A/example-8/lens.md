# Eyepiece of a display worn on the head, 2 elements, 21.9 mm

- lens: US5812100A/example-8
- source: US5812100A
- example: Example 8 in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 21.86
- half_field_deg: 23.3
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece by Olympus from the patent "Image display apparatus": one cemented lens with an aspheric
surface between the eye and a small display. The focal length is 21.9 mm (calculated).

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of -1000 from surface 1.
- Stop: surface 1.
- Aperture: 4 mm diameter at the stop.
- Half field: 23.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 20 | air | pupil of the eye |
| 2 | 18.04461 | 5 | 1.846658 / 23.9 | element 1 |
| 3 | 12.03621 | 8 | 1.620411 / 60.3 | element 2 |
| 4 | -29.43062 | 15.050168 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | -1 | 5.00369E-05 | -2.61038E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_distance | distance of the display behind the last surface |  | 15.050168 | mm | 0.32 | printed | Example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the eye to the display, as the patent prints it. The picture is seen 1 m in
  front of the eye: the light converges behind the pupil, so the object distance is -1000.
- The paraxial image lies 15.314 mm behind the last surface; the display stands 15.050 mm behind it,
  a compromise for the whole field.
- Field: the text prints a field of view of 38 by 29 degrees with a 0.7-inch display; the half field
  is that of the corner. The picture is meant to be good within 20 by 15 degrees; the rays
  of the edge are cut off or left unsharp on purpose.
- The table was read by an AI from the text of the patent and traced before it was taken.
