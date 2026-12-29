# Viewfinder eyepiece, 3 lenses, 25.3 to 25.9 mm

- lens: US8531774B2/example-1
- source: US8531774B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: eyepiece
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 25.2998 to 25.9212
- half_field_deg: 13.01 to 13.32
- object_field_mm: 6
- wavelength_um: 0.5876
- reading: AI

## Description

The eyepiece of an electronic viewfinder by Yuki Kubota for Olympus. The eye looks through three
plastic lenses at a small display, which seems to be far away and much larger. The middle lens moves
to adapt the viewfinder to the user's eyesight, the dioptre setting. It is a good test of a stop
outside the lens, of aspheres with a conic constant and of an object that touches the first surface.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Light goes from the display to the eye, from left to right.

## System

- Object: the display, in contact with surface 1. The largest object height is 6.
- Stop: surface 11, the virtual stop where the pupil of the eye is. It is the last surface.
- Aperture: 8 mm diameter at the stop.
- Field: object heights up to 6. The patent prints the full angle at the eye.
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: virtual. The light leaves nearly parallel. There is no image plane.

| position | dioptre | d4 | d6 | focal length | full angle at the eye (deg) |
|---|---|---|---|---|---|
| minus1 | -1 | 14.95511 | 1.04941 | 25.6333 | 26.32 |
| plus1 | +1 | 14.2643 | 1.74022 | 25.2998 | 26.64 |
| minus3 | -3 | 15.63614 | 0.36838 | 25.9212 | 26.02 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.2 | 1.51633 / 64.14 | cover glass of the display |
| 2 | infinity | 3.0104 | air |  |
| 3 | -42.803 | 4.8686 | 1.5311 / 55.91 | element 1 |
| 4 | -13.2295 | d4 | air | asphere |
| 5 | -10.6971 | 1 | 1.63493 / 23.9 | element 2, asphere |
| 6 | -42.9566 | d6 | air | asphere |
| 7 | 16.5376 | 6.9358 | 1.5311 / 55.91 | element 3, asphere |
| 8 | -15.6307 | 0.5 | air | asphere |
| 9 | infinity | 1 | 1.51633 / 64.14 | window |
| 10 | infinity | 10.63 | air |  |
| 11 | infinity | 0 | air | stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 3.6139E-05 | -3.2921E-07 | 1.7284E-09 | 0 |
| 5 | 0.0778 | 6.8222E-04 | -1.0265E-05 | 1.5609E-07 | -2.4958E-09 |
| 6 | 2.9954 | 5.2026E-04 | -7.0379E-06 | 0 | 0 |
| 7 | 1.4668 | -1.134E-04 | 1.1113E-07 | 0 | 0 |
| 8 | -1.1538 | 4.6687E-05 | -5.7404E-07 | 1.2553E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_minus1 | focal length of the whole system | position minus1 | 25.6333 | mm | 0.103 | printed | TABLE-US-00001, Data Set 1 |
| f_plus1 | focal length of the whole system | position plus1 | 25.2998 | mm | 0.101 | printed | TABLE-US-00001, Data Set 1 |
| f_minus3 | focal length of the whole system | position minus3 | 25.9212 | mm | 0.104 | printed | TABLE-US-00001, Data Set 1 |
| f_element1 | focal length of element 1 in air |  | 34.105 | mm | 0.273 | printed | TABLE-US-00001, Data Set 2 |
| f_element2 | focal length of element 2 in air |  | -22.7077 | mm | 0.182 | printed | TABLE-US-00001, Data Set 2 |
| f_element3 | focal length of element 3 in air |  | 16.3533 | mm | 0.131 | printed | TABLE-US-00001, Data Set 2 |
| dioptre_minus1 | 1000 / distance in mm from the stop to the paraxial image of the display, negative if the image is on the side of the display | position minus1 | -1 | 1/m | 0.1 | printed | TABLE-US-00001, Variable Separation Data |
| dioptre_plus1 | 1000 / distance in mm from the stop to the paraxial image of the display, negative if the image is on the side of the display | position plus1 | 1 | 1/m | 0.1 | printed | TABLE-US-00001, Variable Separation Data |
| dioptre_minus3 | 1000 / distance in mm from the stop to the paraxial image of the display, negative if the image is on the side of the display | position minus3 | -3 | 1/m | 0.1 | printed | TABLE-US-00001, Variable Separation Data |
| angle_minus1 | twice the angle to the axis, at the stop, of the real ray from object height 6 through the center of the stop | position minus1, 0.5876 um | 26.32 | degrees | 0.526 | printed | TABLE-US-00001, Data Set 1 |
| angle_plus1 | twice the angle to the axis, at the stop, of the real ray from object height 6 through the center of the stop | position plus1, 0.5876 um | 26.64 | degrees | 0.533 | printed | TABLE-US-00001, Data Set 1 |
| angle_minus3 | twice the angle to the axis, at the stop, of the real ray from object height 6 through the center of the stop | position minus3, 0.5876 um | 26.02 | degrees | 0.52 | printed | TABLE-US-00001, Data Set 1 |

## Printed but not compared

- Full length: it follows from the table by adding.
- The values of the conditions in the patent claims: they follow from the numbers above.
- The aberration plots: not read. See the PDF.

## Notes

- An AI read the table from the patent text and compared every number with the PDF.
- The patent gives the dioptre as a whole number. The tolerance of 0.1 is a choice.
- Examples 3, 4 and 7 of the patent are left out. The printed focal lengths do not follow from their
  tables.
- Stephen Remillard goes through this patent in the video "Electronic Viewfinder Eyepiece Design: A
  Patent Study", https://www.youtube.com/watch?v=fstWuFFg4k8. It shows results for example 7 only,
  so no value here is from it.
