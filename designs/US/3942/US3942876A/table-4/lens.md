# Telephoto lens, 6 elements, 200 mm, f/3.0

- lens: US3942876A/table-4
- source: US3942876A
- example: TABLE IV in text.md, FIG. 5
- type: telephoto lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity and finite
- focal_length_mm: 200
- f_number: 3.0
- half_field_deg: 6.2
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens for 35 mm film cameras (24 x 36 mm) by Ellis I. Betensky for Ponder & Best. The
front groups move to focus. The last element, which the patent calls the corrector, stays fixed in
front of the film. The table does not give the printed focal length, so it has a mistake somewhere.
It is included because an engineer entered exactly these numbers in Zemax and published the results,
among them the third-order aberrations of every surface. That makes it a good test of aberration
calculations and of a finite object.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Seidel coefficients are wavefront coefficients in mm, for the full stop and the field given below.
  With y and u the height and angle of the paraxial marginal ray, and yb and ub those of the chief
  ray, c = 1/radius, A = n (u + y c), B = n (ub + yb c), H = n (ub y - u yb), and D() the
  change at the surface:
  S1 = -A² y D(u/n), S2 = -A B y D(u/n), S3 = -B² y D(u/n), S4 = -H² c D(1/n),
  S5 = (B/A) (S3 + S4). The image height is positive.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7. The patent only says that the stop is in this air space. Zemax used the middle of
  it, see the notes.
- Entrance pupil diameter: 66.667. It is the focal length divided by the F-number, at infinity. In
  the video position the radius of the stop is 18.3.
- Field: image heights up to 21.6. The patent gives the 24 x 36 mm frame. The Seidel coefficients
  are for an object point 258.072 mm from the axis. Its paraxial chief ray meets the image plane
  21.22 mm from the axis.
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness. In the video position it is 64.1 mm from
  the last surface.

| position | object distance | d11 | d13 |
|---|---|---|---|
| infinity | infinity | 3.2 | 77.5 |
| close | 2372 | 15 | 77.5 |
| video | 2372 | 13.9336 | 64.1 |

d11 changes when focusing. So does d13, but only in the video. The object distance is measured from
surface 1 in the video position. The patent does not say from where it measures its own.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.828 | 12 | 1.56873 / 63.1 | element 1 |
| 2 | 3586 | 0.5 | air |  |
| 3 | 62.384 | 11.3 | 1.5168 / 64.2 | element 2 |
| 4 | 428.03 | 5.46 | air |  |
| 5 | -254.83 | 4.13 | 1.80518 / 25.5 | element 3 |
| 6 | 64.06 | 14.605 | air |  |
| 7 | infinity | 14.605 | air | stop |
| 8 | -1567 | 5.61 | 1.80518 / 25.5 | element 4 |
| 9 | -54.7 | 5.24 | air |  |
| 10 | -38.14 | 1.85 | 1.7127 / 43.3 | element 5 |
| 11 | -157.93 | d11 | air |  |
| 12 | 71.98 | 2 | 1.57957 / 53.7 | element 6, corrector |
| 13 | 47.56 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | position infinity | 200 | mm | 0.8 | printed | text next to TABLE IV |
| bf | paraxial back focus from the last surface | position infinity | 77.5 | mm | 0.31 | printed | TABLE IV |
| f_corrector | focal length of the last element in air |  | -240.4 | mm | 1.92 | printed | text next to TABLE IV |
| f_video | focal length | position video | 173.93 | mm | 0.174 | zemax | Zemax OpticStudio 21.3.2 in the video, 5:36 |
| epd_video | diameter of the paraxial entrance pupil | position video | 63.263 | mm | 0.0633 | zemax | Zemax OpticStudio 21.3.2 in the video, 5:36 |
| S1_1 | Seidel coefficient S1 of surface 1 | position video | 1.245083 | mm | 0.00125 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S2_1 | Seidel coefficient S2 of surface 1 | position video | -0.063220 | mm | 6.32e-05 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S3_1 | Seidel coefficient S3 of surface 1 | position video | 0.003210 | mm | 5e-06 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S4_1 | Seidel coefficient S4 of surface 1 | position video | 0.071176 | mm | 7.12e-05 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S5_1 | Seidel coefficient S5 of surface 1 | position video | -0.003777 | mm | 5e-06 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S1_2 | Seidel coefficient S1 of surface 2 | position video | 0.384678 | mm | 0.000385 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S2_2 | Seidel coefficient S2 of surface 2 | position video | -0.244176 | mm | 0.000244 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S3_2 | Seidel coefficient S3 of surface 2 | position video | 0.154992 | mm | 0.000155 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S4_2 | Seidel coefficient S4 of surface 2 | position video | -0.001128 | mm | 5e-06 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S5_2 | Seidel coefficient S5 of surface 2 | position video | -0.097666 | mm | 9.77e-05 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S1_3 | Seidel coefficient S1 of surface 3 | position video | -0.047088 | mm | 4.71e-05 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S2_3 | Seidel coefficient S2 of surface 3 | position video | -0.023723 | mm | 2.37e-05 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S3_3 | Seidel coefficient S3 of surface 3 | position video | -0.011952 | mm | 1.2e-05 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S4_3 | Seidel coefficient S4 of surface 3 | position video | 0.060934 | mm | 6.09e-05 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S5_3 | Seidel coefficient S5 of surface 3 | position video | 0.024678 | mm | 2.47e-05 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S1_4 | Seidel coefficient S1 of surface 4 | position video | 1.248365 | mm | 0.00125 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S2_4 | Seidel coefficient S2 of surface 4 | position video | -0.615183 | mm | 0.000615 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S3_4 | Seidel coefficient S3 of surface 4 | position video | 0.303157 | mm | 0.000303 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S4_4 | Seidel coefficient S4 of surface 4 | position video | -0.008881 | mm | 8.88e-06 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S5_4 | Seidel coefficient S5 of surface 4 | position video | -0.145016 | mm | 0.000145 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S1_5 | Seidel coefficient S1 of surface 5 | position video | -2.656383 | mm | 0.00266 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S2_5 | Seidel coefficient S2 of surface 5 | position video | 1.092021 | mm | 0.00109 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S3_5 | Seidel coefficient S3 of surface 5 | position video | -0.448922 | mm | 0.000449 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S4_5 | Seidel coefficient S4 of surface 5 | position video | -0.019528 | mm | 1.95e-05 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S5_5 | Seidel coefficient S5 of surface 5 | position video | 0.192577 | mm | 0.000193 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S1_6 | Seidel coefficient S1 of surface 6 | position video | 0.018028 | mm | 1.8e-05 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S2_6 | Seidel coefficient S2 of surface 6 | position video | 0.016111 | mm | 1.61e-05 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S3_6 | Seidel coefficient S3 of surface 6 | position video | 0.014399 | mm | 1.44e-05 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S4_6 | Seidel coefficient S4 of surface 6 | position video | -0.077683 | mm | 7.77e-05 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S5_6 | Seidel coefficient S5 of surface 6 | position video | -0.056558 | mm | 5.66e-05 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S1_8 | Seidel coefficient S1 of surface 8 | position video | -0.057714 | mm | 5.77e-05 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S2_8 | Seidel coefficient S2 of surface 8 | position video | 0.059317 | mm | 5.93e-05 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S3_8 | Seidel coefficient S3 of surface 8 | position video | -0.060965 | mm | 6.1e-05 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S4_8 | Seidel coefficient S4 of surface 8 | position video | -0.003176 | mm | 5e-06 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S5_8 | Seidel coefficient S5 of surface 8 | position video | 0.065922 | mm | 6.59e-05 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S1_9 | Seidel coefficient S1 of surface 9 | position video | 2.288465 | mm | 0.00229 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S2_9 | Seidel coefficient S2 of surface 9 | position video | -0.264989 | mm | 0.000265 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S3_9 | Seidel coefficient S3 of surface 9 | position video | 0.030684 | mm | 3.07e-05 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S4_9 | Seidel coefficient S4 of surface 9 | position video | 0.090976 | mm | 9.1e-05 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S5_9 | Seidel coefficient S5 of surface 9 | position video | -0.014087 | mm | 1.41e-05 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S1_10 | Seidel coefficient S1 of surface 10 | position video | -2.444317 | mm | 0.00244 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S2_10 | Seidel coefficient S2 of surface 10 | position video | 0.108585 | mm | 0.000109 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S3_10 | Seidel coefficient S3 of surface 10 | position video | -0.004824 | mm | 5e-06 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S5_10 | Seidel coefficient S5 of surface 10 | position video | 0.005622 | mm | 5.62e-06 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S1_11 | Seidel coefficient S1 of surface 11 | position video | 0.151183 | mm | 0.000151 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S2_11 | Seidel coefficient S2 of surface 11 | position video | -0.089698 | mm | 8.97e-05 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S3_11 | Seidel coefficient S3 of surface 11 | position video | 0.053219 | mm | 5.32e-05 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S4_11 | Seidel coefficient S4 of surface 11 | position video | 0.029397 | mm | 2.94e-05 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S5_11 | Seidel coefficient S5 of surface 11 | position video | -0.049017 | mm | 4.9e-05 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S1_12 | Seidel coefficient S1 of surface 12 | position video | -0.001966 | mm | 5e-06 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S2_12 | Seidel coefficient S2 of surface 12 | position video | 0.011812 | mm | 1.18e-05 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S3_12 | Seidel coefficient S3 of surface 12 | position video | -0.070950 | mm | 7.1e-05 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S4_12 | Seidel coefficient S4 of surface 12 | position video | 0.056872 | mm | 5.69e-05 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S5_12 | Seidel coefficient S5 of surface 12 | position video | 0.084568 | mm | 8.46e-05 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S1_13 | Seidel coefficient S1 of surface 13 | position video | 0.001536 | mm | 5e-06 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S2_13 | Seidel coefficient S2 of surface 13 | position video | 0.009569 | mm | 9.57e-06 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S3_13 | Seidel coefficient S3 of surface 13 | position video | 0.059609 | mm | 5.96e-05 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S4_13 | Seidel coefficient S4 of surface 13 | position video | -0.086073 | mm | 8.61e-05 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S5_13 | Seidel coefficient S5 of surface 13 | position video | -0.164857 | mm | 0.000165 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S1_sum | sum of S1 over all surfaces | position video | 0.129870 | mm | 0.00013 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S2_sum | sum of S2 over all surfaces | position video | -0.003575 | mm | 5e-06 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S3_sum | sum of S3 over all surfaces | position video | 0.021656 | mm | 2.17e-05 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S4_sum | sum of S4 over all surfaces | position video | -0.008840 | mm | 8.84e-06 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| S5_sum | sum of S5 over all surfaces | position video | -0.157612 | mm | 0.000158 | zemax | Zemax OpticStudio 21.3.2 in the video, 6:55 and 7:46 |
| wavefront_pv | largest minus smallest wavefront error, full pupil | position video, axis, 0.5876 um | 13.3444 | waves | 0.133 | zemax | Zemax OpticStudio 21.3.2 in the video, 9:10 |
| wavefront_rms | RMS wavefront error, piston removed | position video, axis, 0.5876 um | 3.8939 | waves | 0.0389 | zemax | Zemax OpticStudio 21.3.2 in the video, 9:10 |

## Printed but not compared

- Distance from the front to the film, 157.9, and the telephoto ratio .79: they follow from the
  table by adding and dividing.
- The nearest object distance, 2372: the patent does not say from where it is measured. From the
  table the lens focuses 1370 mm in front of surface 1. That is far from the printed value, like the
  focal length.
- From the video: the spot size for an object at 6000 mm (6:33; 72 um shown, 95 um in a separate
  calculation) and the working F-number (3.312 shown, 3.164 calculated). The screens do not show the
  settings that would explain the difference.
- The total length in Zemax, 155.334, is the sum of the distances.

## Notes

- An AI compared every number of the table with the PDF.
- The printed focal length, back focus and corrector focal length do not follow from the table: it
  gives 183.4, 67.4 and -249.4. The PDF has the same numbers as the table here. No single changed
  digit was found that cures all three. `f`, `bf` and `f_corrector` are therefore doubtful.
- The values with evidence `zemax` are not from the patent. Stephen Remillard entered this table in
  Zemax OpticStudio and shows the results in the video "Telephoto Prime Lens Design: A Patent
  Study", https://www.youtube.com/watch?v=DPVd1hPC5OQ (see [source.md](../source.md) for the date
  and the times). An AI read them from the screen. The Zemax file has d11 = 13.9336 and the image
  64.1 mm from the last surface for an object at 2372 mm, which is the position `video`.
- The video does not show the field that Zemax used for the Seidel coefficients. S1 does not depend
  on it. The object height above was found from S4 of surface 10 alone (-0.121727), so that value is
  not in the table of expected results. All others then agree with a separate calculation within a
  tenth of their tolerances.
