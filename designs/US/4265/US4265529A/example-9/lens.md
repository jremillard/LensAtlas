# Viewfinder eyepiece with pentaprism, 2 elements, f = 61.13 mm

- lens: US4265529A/example-9
- source: US4265529A
- example: Example 9
- type: viewfinder
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

The eye part of a single-lens reflex camera viewfinder. The picture of the camera lens lies on the
focusing screen. A condenser lens and the pentaprism follow, then the eyepiece: a positive lens,
here of acrylic plastic with one aspheric face, and a negative meniscus of dense flint glass. From
the patent "Camera viewfinder".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0.3 from surface 1.
- Stop: 15 behind surface 8, calculated.
- Aperture: not given in the text. The pupil of the eye is about 3 mm wide.
- Field: not given in the text. The camera is for 35 mm film in the drawing, so object heights up to
  21 would fill the picture.
- Image plane: the lens makes a far virtual image for the eye. The last thickness is the paraxial
  image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3.4 | 1.523 / 58.6 | condenser lens |
| 2 | -78.32 | 0.2 | air |  |
| 3 | infinity | 75.22 | 1.51633 / 64.1 | pentaprism, unfolded |
| 4 | infinity | 5.3 | air |  |
| 5 | 33.003 | 4.4 | 1.493 / 54.2 | asphere |
| 6 | -36.657 | 1 | air |  |
| 7 | -36.464 | 1.2 | 1.7552 / 27.5 |  |
| 8 | -89.442 | -985.8627 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 5 | 0 | -5E-06 | 5E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| eyepiece | focal length of the eyepiece | surfaces 5 to 8 alone | 61.13 | mm | 0.245 | printed | text after the table of Example 7 |
| diopter | convergence of the light at the eye |  | -1 | 1/m | 0.1 | printed | text after the table of Example 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the focusing screen.
- Stop: the pupil of the eye. Its place is not printed; 15 mm behind the last surface is a usual
  distance and only chosen here.
- From the table the focal length of the eyepiece is 61.13 mm (printed 61.13), and the light leaves
  with -1.01 dioptres (printed -1.0). The patent prints "Visible Power" and "Visibility" for it.
- The patent gives this example as Example 7 with an aspheric surface 5. Equation: x = c y² / (1 +
  √(1 - c² y²)) + B y⁴ + C y⁶. The equation is a picture in the text; the powers are the usual ones
  for these letters, and with them the coefficients are of a sensible size.
- C5 is printed as 5.86 x 10^-8 in the list and as 5 x 10^-8 in the description. The value of the
  description is used, which is the same as in Examples 3 and 6.
- The table was read by an AI from the text of the patent and traced before it was taken.
