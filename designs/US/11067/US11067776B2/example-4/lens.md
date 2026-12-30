# Projection lens with an image inside, 18 elements, 1 mm, f/1.6

- lens: US11067776B2/example-4
- source: US11067776B2
- example: Example 4, in text.md
- type: projection lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 1.6
- half_field_deg: 70.9
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with an image inside by Fujifilm from the patent "Imaging optical system,
projection display device, and imaging apparatus". It has 18 elements with 8 aspheric surfaces. The
focal length is 1 mm at f/1.6, with a half field of 70.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 114.876 from surface 1.
- Stop: surface 26.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 70.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.008 | 0.7994 | 1.53158 / 55.08 | asphere |
| 2 | -8.4314 | 3.4485 | air | asphere |
| 3 | 14.5723 | 0.398 | 1.83481 / 42.72 |  |
| 4 | 4.5077 | 2.2979 | air |  |
| 5 | 37.7511 | 0.2834 | 1.83481 / 42.72 |  |
| 6 | 4.1091 | 6.6375 | air |  |
| 7 | -19.5674 | 3.5638 | 1.48749 / 70.24 |  |
| 8 | -6.4464 | 0.0484 | air |  |
| 9 | 12.0307 | 0.7747 | 1.84667 / 23.79 |  |
| 10 | 31.9799 | 9.7968 | air |  |
| 11 | 12.9561 | 2.8439 | 1.62041 / 60.29 |  |
| 12 | -6.8017 | 0.2599 | 1.80518 / 25.46 |  |
| 13 | 6.6795 | 4.0277 | 1.497 / 81.61 |  |
| 14 | -8.169 | 0.1348 | air |  |
| 15 | -9.7623 | 0.8016 | 1.51007 / 56.24 | asphere |
| 16 | -6.5345 | 13.5556 | air | asphere |
| 17 | 23.2268 | 2.8208 | 1.5168 / 64.20 |  |
| 18 | -20.5472 | 3.7612 | air |  |
| 19 | -13.1694 | 0.7786 | 1.51007 / 56.24 | asphere |
| 20 | -14.8313 | 5.5131 | air | asphere |
| 21 | -6.8711 | 0.9635 | 1.51007 / 56.24 | asphere |
| 22 | -6.7669 | 5.4689 | air | asphere |
| 23 | 16.9274 | 2.9074 | 1.7859 / 44.20 |  |
| 24 | -7.9306 | 0.4621 | 1.80518 / 25.46 |  |
| 25 | -19.2791 | 5.2742 | air |  |
| 26 | infinity | 1.1883 | air | stop |
| 27 | -4.1996 | 0.3564 | 1.84667 / 23.79 |  |
| 28 | 8.8424 | 1.2417 | 1.53996 / 59.73 |  |
| 29 | -6.1726 | 0.826 | air |  |
| 30 | -77.8408 | 3.0645 | 1.65844 / 50.88 |  |
| 31 | -6.2928 | 0.3347 | air |  |
| 32 | 9.8013 | 1.3159 | 1.80518 / 25.46 |  |
| 33 | 440.8022 | 2.0574 | air |  |
| 34 | infinity | 7.2981 | 1.51633 / 64.14 | plane plate |
| 35 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.508337575 | 3.570519882185E-02 | 1.33432224696E-03 | -1.95364187618E-03 | 1.522218988464E-04 | 3.917000899784E-05 | -5.332658122445E-06 | -4.534177884961E-07 | 9.661407188132E-08 | 2.036506027292E-09 | -1.006822599606E-09 | 1.032834121084E-11 | 6.220857807261E-12 | -1.789612314433E-13 | -2.140557524884E-14 | 8.805331292302E-16 | 3.165689308453E-17 | -1.591441394087E-18 | 6.245560608872E-22 |
| 2 | -5.975261641 | 4.342394787518E-02 | -1.49113220966E-02 | 9.120691695659E-03 | -3.501611261562E-03 | 5.930622057665E-04 | -1.697953687748E-05 | -7.278404742103E-06 | 8.132402114086E-07 | -4.82141475144E-08 | 9.683489890095E-09 | -4.56255834583E-10 | -1.425143884727E-10 | 2.03470364576E-12 | 4.15895701081E-12 | -5.637330044618E-13 | 3.120783030629E-14 | -7.307476065433E-16 | 4.169137056712E-18 |
| 15 | -3.544582602 | 0 | 5.092393877876E-05 | -3.407182764245E-04 | 3.422578466739E-04 | -1.326983405321E-04 | -9.90752389125E-06 | 1.754306763995E-05 | -2.463185992279E-06 | -7.493318120045E-07 | 2.133841891534E-07 | -1.040232832358E-09 | -5.174835912096E-09 | 1.065032662004E-09 | -6.686047743062E-11 | -3.175319065149E-11 | 4.84394472855E-12 | 3.024912820879E-13 | -5.800179252543E-14 |
| 16 | -0.376402304 | 0 | 1.154737009466E-03 | 2.065701728208E-04 | 1.237644354051E-05 | -3.501142144594E-05 | -8.507619416673E-06 | 4.781095900867E-06 | 9.273570001234E-07 | -3.731008186255E-07 | -8.032534345778E-08 | 1.753385902592E-08 | 5.136686355177E-09 | -5.059576803614E-10 | -1.988970633565E-10 | 8.341959748897E-12 | 4.073569777554E-12 | -6.013711519204E-14 | -3.396043839417E-14 |
| 19 | 0 | 0 | -2.608123459409E-04 | -3.661979161398E-05 | 4.700032854755E-05 | 1.93851502934E-06 | -2.279270338461E-06 | -6.292183647086E-08 | 6.962749584386E-08 | 1.307152192594E-09 | -1.644981492989E-09 | -1.654572889704E-11 | 2.363381279074E-11 | 8.586519630069E-14 | -1.41486681404E-13 | 0 | 0 | 0 | 0 |
| 20 | 0 | 0 | -5.326465259268E-04 | 9.695150899208E-05 | 2.250536682963E-05 | 1.578992536924E-06 | -1.861272603754E-06 | -1.111539872669E-08 | 4.091734793108E-08 | 3.200681399506E-10 | -6.823532265192E-10 | -5.343371040783E-12 | 8.380054801822E-12 | 3.00910876588E-14 | -4.880193450801E-14 | 0 | 0 | 0 | 0 |
| 21 | 0 | 0 | 1.048990490185E-03 | 4.540481608739E-04 | 1.502308164538E-05 | -3.431406812733E-05 | 5.835228261311E-06 | -5.322205772217E-07 | -4.00570230511E-07 | 2.380579880957E-07 | -1.406956617544E-08 | -1.569432700989E-08 | 2.271995723995E-09 | 4.869777098309E-10 | -9.171783558132E-11 | -7.442078729488E-12 | 1.636267968371E-12 | 4.495890970682E-14 | -1.116802158607E-14 |
| 22 | 0 | 0 | 1.1305984904E-03 | 2.431770237873E-04 | 2.261994897445E-05 | -2.550088766597E-06 | -5.845776685629E-06 | 2.054963323321E-07 | 6.074465736828E-07 | -4.054203229434E-08 | -4.093172189523E-08 | 2.519569496181E-09 | 1.76214959394E-09 | -7.639049280247E-11 | -4.590549120655E-11 | 1.184923740675E-12 | 6.600228363493E-13 | -7.572587675479E-15 | -4.021887866841E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length (absolute value) |  | 1 | mm | 0.004 | printed | Table 10 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length is 1.
- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
