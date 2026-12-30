# Eyepiece of a display worn on the head, beam splitter prism with concave mirror, 25.0 mm

- lens: US5812100A/example-6
- source: US5812100A
- example: Example 6 in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 25.01
- half_field_deg: 35.9
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece by Olympus from the patent "Image display apparatus". The light of a small display
enters a prism, goes through a half mirror, comes back from a concave mirror and turns at the half
mirror to the eye. The focal length is 25.0 mm (calculated).

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of -1000 from surface 1.
- Stop: surface 1.
- Aperture: 4 mm diameter at the stop.
- Half field: 35.9 degrees.
- Image: surface 6, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 20 | air | pupil of the eye |
| 2 | sphere | 70.19917 | 15.000001 | 1.5254 / 56.3 | front of the prism |
| 3 | sphere | infinity | -15.000001 | mirror | half mirror |
| 4 | sphere | 80.07065 | 26.5 | mirror | concave mirror |
| 5 | even asphere | infinity | 3.495833 | air | asphere, to the image |
| 6 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -1 | 8.52957E-05 | 1.32225E-07 | -4.58379E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_distance | distance of the display behind the last surface |  | 3.495833 | mm | 0.2 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the eye to the display, as the patent prints it. The picture is seen 1 m in
  front of the eye: the light converges behind the pupil, so the object distance is -1000.
- The half mirror stands at 45 degrees. Here the light path is drawn straight, with the half mirror
  as a plane mirror across it; this does not change the picture.
- The light goes through the half mirror again between surfaces 4 and 5.
- The paraxial image lies 3.325 mm behind the last surface; the display stands 3.496 mm behind it, a
  compromise for the whole field.
- Field: the text prints a field of view of 60 by 47 degrees with a 1.3-inch display; the half field
  is that of the corner. The picture is meant to be good within 30 by 23 degrees; the rays
  of the edge are cut off or left unsharp on purpose.
- The table was read by an AI from the text of the patent and traced before it was taken.
