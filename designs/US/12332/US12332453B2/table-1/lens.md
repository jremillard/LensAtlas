# Folded headset lens ("pancake" lens) with Forbes surfaces, 3 elements

- lens: US12332453B2/table-1
- source: US12332453B2
- example: tables 1 and 2
- type: eyepiece
- elements: 3
- surfaces: Forbes Qcon, mirror
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 15.6
- f_number: not given
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a virtual reality headset by SAMSUNG ELECTRONICS CO., LTD., from the patent "Lens based
on human visual system, video see-through apparatus employing the lens, and method of designing the
lens". The path of the light is folded: it is reflected at the half mirror on the back of the second
element and again at the flat back of the first one, so it goes through the second element three
times. Five faces are Forbes Qcon polynomials up to order 30. The lens is designed for an eye that
turns: every direction of gaze has its own place for the pupil.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- The table goes from the eye to the display, against the light. Thickness is the distance to the
  next surface along z.
- After a mirror the light runs the other way, so the thickness is negative until the next mirror.
  The material after a mirror is the one before it.
- Index and Abbe number are at the d line (587.6 nm).
- A negative object distance is a virtual object: the rays from the eye run towards a point 1000 mm
  to the right of surface 1. That is the picture that the eye sees, 1 m in front of it.
- Forbes Qcon asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + u⁴ (sum of Q_m Qcon_m(u²)), with u =
  r/r_norm. Qcon_m(x) is the Jacobi polynomial P_m^(0,4)(2x - 1): Qcon_0 = 1, Qcon_1 = 6x - 5 and so
  on.

## System

- Object at a distance of -1000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 10), (0, 20), (0, 30), (0, 39).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 12, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 13 | air | stop, the pupil of the eye |
| 2 | even asphere | 86.00273 | 1.482 | 1.65 / 21.825 | S2 in the patent, element 1, Forbes Qcon |
| 3 | sphere | infinity | 0.1 | air | S3 in the patent |
| 4 | even asphere | 303.39952 | 9.882 | 1.545 / 56 | S4 in the patent, element 2, Forbes Qcon |
| 5 | even asphere | -73.03353 | -9.882 | mirror | S5 in the patent, half mirror, Forbes Qcon |
| 6 | even asphere | 303.39952 | -0.1 | air | S4-2 in the patent, the same face as surface 4 |
| 7 | sphere | infinity | 0.1 | mirror | S3-2 in the patent, reflective polarizer, the same face as surface 3 |
| 8 | even asphere | 303.39952 | 9.882 | 1.545 / 56 | S4-3 in the patent, the same face as surface 4 |
| 9 | even asphere | -73.03353 | 0.1 | air | S5-2 in the patent, the same face as surface 5 |
| 10 | even asphere | 18.32469 | 6.1 | 1.671 / 19.2 | S6 in the patent, element 3, Forbes Qcon |
| 11 | even asphere | -13.14568 | 0.5 | air | S7 in the patent, Forbes Qcon, to the image |
| 12 | sphere | infinity |  |  | image, the display |

Materials are index / Abbe number.

| surface | K | r_norm | Q0 | Q1 | Q2 | Q3 | Q4 | Q5 | Q6 | Q7 | Q8 | Q9 | Q10 | Q11 | Q12 | Q13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 20.88971 | -3.38744 | 0.09960 | -0.17113 | 0.05539 | -0.00443 | 0.01510 | -0.00604 | -0.00024 | -0.00009 | 0.00033 | -0.00025 | 0.00004 | -0.00008 | -0.00008 |
| 4 | 0 | 27.32217 | 0.63833 | -0.94522 | -0.04808 | -0.00715 | -0.00594 | -0.00356 | 0.00165 | 0.00163 | 0.00038 | -0.00026 | -0.00014 | 0 | 0 | 0 |
| 5 | 0 | 29.39824 | -1.01596 | -0.22157 | -0.21500 | 0.02453 | -0.02741 | -0.00110 | -0.00432 | 0.00430 | -0.00137 | -0.00025 | 0 | 0.00007 | 0.00004 | -0.00004 |
| 6 | 0 | 27.32217 | 0.63833 | -0.94522 | -0.04808 | -0.00715 | -0.00594 | -0.00356 | 0.00165 | 0.00163 | 0.00038 | -0.00026 | -0.00014 | 0 | 0 | 0 |
| 8 | 0 | 27.32217 | 0.63833 | -0.94522 | -0.04808 | -0.00715 | -0.00594 | -0.00356 | 0.00165 | 0.00163 | 0.00038 | -0.00026 | -0.00014 | 0 | 0 | 0 |
| 9 | 0 | 29.39824 | -1.01596 | -0.22157 | -0.21500 | 0.02453 | -0.02741 | -0.00110 | -0.00432 | 0.00430 | -0.00137 | -0.00025 | 0 | 0.00007 | 0.00004 | -0.00004 |
| 10 | 0 | 18.19726 | -14.62959 | 2.70179 | -1.20896 | 0.27459 | -0.15955 | 0.00958 | -0.03491 | -0.00154 | 0.00049 | -0.00229 | 0 | -0.00002 | -0.00141 | 0.00063 |
| 11 | 0 | 12.97647 | 10.75154 | -0.81087 | 1.23727 | -0.24098 | 0.41408 | -0.09426 | 0.16640 | -0.07222 | 0.04193 | -0.02417 | -0.00500 | -0.01182 | -0.00189 | -0.00522 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | back focus: distance from surface 11 at which the light of the axis comes together | field (0, 0) deg | 0.5 | mm | 0.02 | printed | table 1, 0.488 + 0.012 |

## Printed but not compared

- Plots of the MTF for four directions of gaze (FIG. 10 to 13): not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. With the object as given here the light of a 4 mm pupil comes together within 0.3 µm on
  the axis and within 10 µm up to 40 degrees. With an object at infinity or on the other side it is
  60 to 120 times worse on the axis.
- Table 1 gives the object distance as -1000, without explaining the sign.
- The last column of table 1 (refract or reflect) contradicts the path of the light at several
  surfaces. The path follows from the distances and the names S4-2, S3-2, S4-3 and S5-2, and it is
  sharp.
- The patent gives a pupil of about 3 to 4 mm and prints no focal length. 15.6 mm is the calculated
  shift of the image over the tangent of a small field angle.
- The conic constants are not printed. They are taken as 0.
- The printed distances of table 1 are rounded to three decimals, the radii are those of table 2.
- A second AI compared the numbers with the source. What it found is corrected here: a note.
