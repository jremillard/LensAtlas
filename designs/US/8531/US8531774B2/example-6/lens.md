# Viewfinder eyepiece, 3 lenses and a prism, 24.3 to 25.9 mm

- lens: US8531774B2/example-6
- source: US8531774B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: eyepiece
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 24.2911 to 25.8862
- half_field_deg: 14.69 to 15.12
- object_field_mm: 6.6
- wavelength_um: 0.5876
- reading: AI

## Description

The eyepiece of an electronic viewfinder by Yuki Kubota for Olympus. The eye looks through three
plastic lenses at a small display, which seems to be far away and much larger. The middle lens moves
to adapt the viewfinder to the user's eyesight, the dioptre setting. The light path is folded by a
prism with a mirror face. Here it is unfolded, as in the table, so the prism is a plate of glass. It
is a good test of a stop outside the lens, of aspheres with a conic constant and of an object that
touches the first surface. Its printed data has doubtful aspheres, see the notes.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Light goes from the display to the eye, from left to right.

## System

- Object: the display, in contact with surface 1. The largest object height is 6.6.
- Stop: surface 13, the virtual stop where the pupil of the eye is. It is the last surface.
- Aperture: 8 mm diameter at the stop.
- Field: object heights up to 6.6. The patent prints the full angle at the eye.
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: virtual. The light leaves nearly parallel. There is no image plane.

| position | dioptre | d6 | d8 | focal length | full angle at the eye (deg) |
|---|---|---|---|---|---|
| minus1 | -1 | 3.30044 | 1.04059 | 25.0809 | 29.79 |
| plus1 | +1 | 2.8357 | 1.50533 | 24.2911 | 30.23 |
| minus3 | -3 | 3.75783 | 0.5832 | 25.8862 | 29.37 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2.2 | 1.51633 / 64.14 | cover glass of the display |
| 2 | infinity | 1.7179 | air |  |
| 3 | -24.8 | 2.6577 | 1.5311 / 55.91 | element 1 |
| 4 | -13.6244 | 0.3 | air | asphere |
| 5 | infinity | 14.3 | 1.5168 / 64.2 | prism with a mirror face, unfolded |
| 6 | infinity | d6 | air |  |
| 7 | -8.0864 | 1.5879 | 1.58423 / 30.49 | element 2, asphere |
| 8 | -49.8787 | d8 | air | asphere |
| 9 | 14.0228 | 6 | 1.5311 / 55.91 | element 3, asphere |
| 10 | -12.4951 | 0.5 | air | asphere |
| 11 | infinity | 1 | 1.51633 / 64.14 | window |
| 12 | infinity | 10.63 | air |  |
| 13 | infinity | 0 | air | stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 6.0738E-05 | -1.6702E-06 | 0 | 0 |
| 7 | 0.1344 | 4.1616E-04 | -8.1728E-06 | 1.898E-07 | 1.1916E-09 |
| 8 | 0 | 9.5207E-05 | -4.067E-06 | 6.8437E-08 | 0 |
| 9 | 0.6244 | -6.4692E-05 | 2.1669E-06 | 0 | 0 |
| 10 | -1.2482 | 6.4885E-05 | 3.8895E-07 | 1.7318E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_minus1 | focal length of the whole system | position minus1 | 25.0809 | mm | 0.1 | printed | TABLE-US-00006, Data Set 1 |
| f_plus1 | focal length of the whole system | position plus1 | 24.2911 | mm | 0.0972 | printed | TABLE-US-00006, Data Set 1 |
| f_minus3 | focal length of the whole system | position minus3 | 25.8862 | mm | 0.104 | printed | TABLE-US-00006, Data Set 1 |
| f_element1 | focal length of element 1 in air |  | 52.5897 | mm | 0.421 | printed | TABLE-US-00006, Data Set 2 |
| f_element2 | focal length of element 2 in air |  | -16.754 | mm | 0.134 | printed | TABLE-US-00006, Data Set 2 |
| f_element3 | focal length of element 3 in air |  | 13.5007 | mm | 0.108 | printed | TABLE-US-00006, Data Set 2 |
| dioptre_minus1 | 1000 / distance in mm from the stop to the paraxial image of the display, negative if the image is on the side of the display | position minus1 | -1 | 1/m | 0.1 | printed | TABLE-US-00006, Variable Separation Data |
| dioptre_plus1 | 1000 / distance in mm from the stop to the paraxial image of the display, negative if the image is on the side of the display | position plus1 | 1 | 1/m | 0.1 | printed | TABLE-US-00006, Variable Separation Data |
| dioptre_minus3 | 1000 / distance in mm from the stop to the paraxial image of the display, negative if the image is on the side of the display | position minus3 | -3 | 1/m | 0.1 | printed | TABLE-US-00006, Variable Separation Data |
| angle_minus1 | twice the angle to the axis, at the stop, of the real ray from object height 6.6 through the center of the stop | position minus1, 0.5876 um | 29.79 | degrees | 0.596 | printed | TABLE-US-00006, Data Set 1 |
| angle_plus1 | twice the angle to the axis, at the stop, of the real ray from object height 6.6 through the center of the stop | position plus1, 0.5876 um | 30.23 | degrees | 0.605 | printed | TABLE-US-00006, Data Set 1 |
| angle_minus3 | twice the angle to the axis, at the stop, of the real ray from object height 6.6 through the center of the stop | position minus3, 0.5876 um | 29.37 | degrees | 0.587 | printed | TABLE-US-00006, Data Set 1 |

## Printed but not compared

- Full length: it follows from the table by adding.
- The values of the conditions in the patent claims: they follow from the numbers above.
- The aberration plots: not read. See the PDF.

## Notes

- An AI read the table from the patent text and compared every number with the PDF.
- The patent gives the dioptre as a whole number. The tolerance of 0.1 is a choice.
- The aspheric data is doubtful: in a separate calculation the display height for the printed angles
  is 6.2 and not 6.6. The focal lengths do not depend on it and agree. The PDF has the same numbers.
  With the other sign for A6 of surface 4, or of surface 8, the height would be 6.6, so one of them
  may be a misprint.
- Examples 3, 4 and 7 of the patent are left out. The printed focal lengths do not follow from their
  tables.
- Stephen Remillard goes through this patent in the video "Electronic Viewfinder Eyepiece Design: A
  Patent Study", https://www.youtube.com/watch?v=fstWuFFg4k8. It shows results for example 7 only,
  so no value here is from it.
